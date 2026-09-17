from pathlib import Path
from dataclasses import dataclass, field
from collections import defaultdict
from datetime import datetime, date
import importlib
import re
import sys
import difflib

SCRIPT_DIR = Path(__file__).resolve().parent
REQUIRED_FILES_DIR = SCRIPT_DIR
VULN_DATA_DIR = SCRIPT_DIR / "Vulnerability Data"
OUTPUT_DIR = SCRIPT_DIR / "Generated SIAs"
ALIASES_PATH = REQUIRED_FILES_DIR / "app_aliases.yaml"
TEMPLATE_PATH = REQUIRED_FILES_DIR / "list_template.docx"

for folder in (VULN_DATA_DIR, OUTPUT_DIR):
    folder.mkdir(exist_ok=True, parents=True)

REQUIRED_IMPORTS = {
    "pandas": "pandas",
    "yaml": "pyyaml",
    "docx": "python-docx",
}

missing_packages = []
for import_name, pip_name in REQUIRED_IMPORTS.items():
    try:
        importlib.import_module(import_name)
    except ImportError:
        missing_packages.append(pip_name)

if missing_packages:
    print(f"ERROR: Missing packages: {' '.join(missing_packages)}")
    print(f"Install with: pip install {' '.join(missing_packages)}")
    sys.exit(1)

import pandas as pd
import yaml
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import RGBColor, Inches, Pt
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

BOLD = "\033[1m"
UNDERLINE = "\033[4m"
END = "\033[0m"

TODAY = datetime.now().date()

USDA_DR_TIMEFRAMES = {"critical": 14, "high": 30, "medium": 30, "low": 30}
RESPONSIBILITY_ORDER = ["Application Team", "Platform Owner", "FNS Infrastructure Team"]
SEVERITY_ORDER = ["blocker", "critical", "high", "major", "medium", "minor", "low", "info"]

LIST_STYLES = {
    1: "List Bullet",
    2: "List Bullet 2",
    3: "List Bullet 3",
    4: "List Bullet 4",
}

POLICY_LINKS = {
    "DR 3530-006": (
        "USDA Departmental Regulation (DR) 3530-006, Scanning and Remediation of Configuration and Patch Vulnerabilities",
        "https://www.ocio.usda.gov/sites/default/files/docs/2021/DR3530-006.htm",
    ),
    "DR 3530-007": (
        "USDA Departmental Regulation (DR) 3530-007: Encryption Security and Public Key Infrastructure (PKI)",
        "https://www.ocio.usda.gov/sites/default/files/docs/2021/DR3530-007.htm",
    ),
    "DR 3545-003": (
        "USDA DR 3545-003: Suitability Requirements Permitting Personnel Access to Information Systems",
        "https://www.ocio.usda.gov/sites/default/files/docs/2021/DR3545-003.htm",
    ),
    "DR 3580-004": (
        "USDA DR 3580-004: Securing Remote Access to USDA Information Systems and Client Devices",
        "https://www.ocio.usda.gov/sites/default/files/docs/2021/DR3580-004.htm",
    ),
    "FNA DevOps": (
        "FNA DevOps Platform Security Compliance Requirements",
        "https://fns.sharepoint.usda.gov/sites/OIT/devops/compliance",
    ),
}

FNA_LEADERSHIP_POCS = [
    "Acting ACIO - Christopher Rottler",
    "ACISO - Joseph Binns",
    "OIT TD Director - Sonja Farrell",
    "OIT PMD Director - Nita Worley",
    "OIT PMD ADB Chief - Alexander Pyle",
]

NESSUS_SIGNATURE = {"Application", "Vulnerability Name", "Severity", "Last Observed"}
INVICTI_SIGNATURE = {"WebsiteName", "Title", "Severity", "VulnerabilityOpenDate"}
SONARQUBE_SIGNATURE = {"project", "message", "isd_severity", "FindingType"}
DEFENDER_SIGNATURE = {"subscriptionName", "severity", "recommendationDisplayName"}

SCANNER_SIGNATURES = {
    "Nessus": NESSUS_SIGNATURE,
    "Invicti": INVICTI_SIGNATURE,
    "SonarQube": SONARQUBE_SIGNATURE,
    "Defender for Cloud": DEFENDER_SIGNATURE,
}

SCANNER_APP_FIELD = {
    "Nessus": "Application",
    "Invicti": "WebsiteName",
    "SonarQube": "project",
    "Defender for Cloud": "subscriptionName",
}

ALL_SEC_TOOLS = ["Nessus", "Invicti", "SonarQube", "Defender for Cloud"]

data_issues = []
analyst_flags = []


def normalize(text):
    return re.sub(r"[\s_-]+", "", str(text).strip().lower())


def loose_tokenize(text):
    return [t for t in re.split(r"[\s_\-./]+", str(text).strip().lower()) if t]


def plural(word, n):
    if word.lower() == "vulnerability":
        if n == 1:
            return word
        return "vulnerabilities" if word == "vulnerability" else "Vulnerabilities"
    if n == 1 or word.endswith("s") or word.endswith(")"):
        return word
    return word + "s"


def in_order(keys, preference):
    seen = set()
    for k in preference:
        if k in keys:
            seen.add(k)
            yield k
    for k in keys:
        if k not in seen:
            yield k


def safe_date(series, fmt="%m/%d/%Y"):
    values = pd.to_datetime(series, errors="coerce", utc=True, format="mixed")
    values = values.dropna()
    if len(values) == 0:
        return "Unknown"
    return values.max().strftime(fmt)


def ask(prompt, default=None):
    suffix = f" [{default}]" if default is not None else ""
    answer = input(f"{prompt}{suffix}: ").strip()
    return answer if answer else (default or "")


def ask_yes_no(prompt, default=None):
    default_hint = {"y": "Y/n", "n": "y/N"}.get(default, "y/n")
    while True:
        answer = input(f"{prompt} ({default_hint}): ").strip().lower()
        if not answer and default:
            return default == "y"
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("ERROR: please answer yes or no.")


def ask_choice(prompt, options):
    menu = "\n".join(f"{i + 1}. {o}" for i, o in enumerate(options))
    while True:
        print(prompt)
        print(menu)
        raw = input("Enter a number: ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1]
        print("ERROR: invalid selection.")



@dataclass
class AppAliasBook:
    preferred_to_aliases: dict
    alias_to_preferred: dict

    def resolve(self, name):
        return self.alias_to_preferred.get(normalize(name))

    def preferred_names(self):
        return list(self.preferred_to_aliases.keys())


def load_alias_book(path):
    if not path.exists():
        data_issues.append(f"Alias file not found at {path}; starting with an empty mapping.")
        return AppAliasBook({}, {})

    with path.open() as f:
        raw = yaml.safe_load(f) or {}

    alias_to_preferred = {}
    for preferred_name, aliases in raw.items():
        for name in [preferred_name, *(aliases or [])]:
            key = normalize(name)
            existing = alias_to_preferred.get(key)
            if existing and existing != preferred_name:
                analyst_flags.append(
                    f"Alias collision: {name!r} maps to both {existing!r} and {preferred_name!r} in app_aliases.yaml."
                )
                continue
            alias_to_preferred[key] = preferred_name

    return AppAliasBook(raw, alias_to_preferred)


def save_alias_book(book, path):
    with path.open("w") as f:
        yaml.safe_dump(book.preferred_to_aliases, f, sort_keys=True, allow_unicode=True)


@dataclass
class AliasSuggestion:
    unmapped_value: str
    source: str
    suggested_app: str
    confidence: str
    reason: str


STRUCTURAL_TOKENS = {
    "fns", "fnc", "fnp", "fna", "azure", "aws", "usda",
    "prod", "production", "dev", "development", "test", "uat", "qa",
    "preprod", "stage", "staging", "app", "apps", "web", "api", "db",
}


def score_candidate(unmapped_norm, unmapped_tokens, preferred_name, book):
    candidate_names = [preferred_name, *book.preferred_to_aliases.get(preferred_name, [])]
    best_score = 0.0
    best_reason = ""
    meaningful_unmapped_tokens = [t for t in unmapped_tokens if t not in STRUCTURAL_TOKENS]

    for candidate in candidate_names:
        candidate_norm = normalize(candidate)
        candidate_tokens = loose_tokenize(candidate)
        meaningful_candidate_tokens = [t for t in candidate_tokens if t not in STRUCTURAL_TOKENS]

        if candidate_norm and (candidate_norm in unmapped_norm or unmapped_norm in candidate_norm):
            specificity = min(len(candidate_norm), len(unmapped_norm)) / max(len(candidate_norm), len(unmapped_norm))
            score = 0.85 + 0.1 * specificity
            reason = f"substring match against known name/alias {candidate!r}"
        else:
            meaningful_overlap = set(meaningful_unmapped_tokens) & set(meaningful_candidate_tokens)
            if meaningful_overlap:
                score = 0.35 + 0.15 * len(meaningful_overlap)
                reason = f"token overlap ({sorted(meaningful_overlap)}) with {candidate!r}"
            else:
                meaningful_unmapped_norm = "".join(meaningful_unmapped_tokens)
                meaningful_candidate_norm = "".join(meaningful_candidate_tokens)
                ratio = difflib.SequenceMatcher(None, meaningful_unmapped_norm, meaningful_candidate_norm).ratio()
                score = ratio * 0.5
                reason = f"fuzzy similarity to {candidate!r}"

        if score > best_score:
            best_score, best_reason = score, reason

    return best_score, best_reason


def confidence_bucket(score):
    if score >= 0.75:
        return "High"
    if score >= 0.45:
        return "Medium"
    return "Low"


def suggest_alias(unmapped_value, source, book):
    unmapped_norm = normalize(unmapped_value)
    unmapped_tokens = loose_tokenize(unmapped_value)

    best_app, best_score, best_reason = None, 0.0, ""
    for preferred_name in book.preferred_names():
        score, reason = score_candidate(unmapped_norm, unmapped_tokens, preferred_name, book)
        if score > best_score:
            best_app, best_score, best_reason = preferred_name, score, reason

    if best_app is None or best_score < 0.3:
        return None

    return AliasSuggestion(unmapped_value, source, best_app, confidence_bucket(best_score), best_reason)


def collect_unmapped_identifiers(datasets, book):
    unmapped = {}
    for tool, df in datasets.items():
        field = SCANNER_APP_FIELD[tool]
        if df is None or field not in df.columns:
            continue
        for value in df[field].dropna().unique():
            if book.resolve(value) is None:
                unmapped.setdefault(normalize(value), (str(value), tool))
    return list(unmapped.values())


def audit_unmapped_identifiers(datasets, book):
    suggestions = []
    for value, tool in collect_unmapped_identifiers(datasets, book):
        suggestion = suggest_alias(value, tool, book)
        if suggestion:
            suggestions.append(suggestion)
        else:
            analyst_flags.append(f"Unmapped identifier {value!r} (from {tool}) has no confident match to any known application.")
    return suggestions


def review_alias_suggestions(suggestions, book):
    if not suggestions:
        return

    print(f"\n{BOLD}{UNDERLINE}Application Alias Audit{END}")
    print("The following identifiers were found in scanner data but are not in app_aliases.yaml:\n")

    for s in sorted(suggestions, key=lambda x: {"High": 0, "Medium": 1, "Low": 2}[x.confidence]):
        print(f"Unmapped: {s.unmapped_value}  (source: {s.source})")
        print(f"  Suggested application: {s.suggested_app}")
        print(f"  Confidence: {s.confidence}")
        print(f"  Reason: {s.reason}")

        if s.confidence != "Low" and ask_yes_no(f"  Add {s.unmapped_value!r} as an alias of {s.suggested_app!r}?", default="n"):
            book.preferred_to_aliases.setdefault(s.suggested_app, [])
            if s.unmapped_value not in book.preferred_to_aliases[s.suggested_app]:
                book.preferred_to_aliases[s.suggested_app].append(s.unmapped_value)
                book.alias_to_preferred[normalize(s.unmapped_value)] = s.suggested_app
                save_alias_book(book, ALIASES_PATH)
                print(f"  Added. app_aliases.yaml updated.\n")
            else:
                print()
        else:
            print()


def belongs_to_app(record_name, preferred_name, book):
    return book.resolve(record_name) == preferred_name


def detect_scanner_type(columns, filename):
    columns = set(columns)
    best_tool, best_score = None, 0
    for tool, signature in SCANNER_SIGNATURES.items():
        score = len(signature & columns)
        if score > best_score:
            best_tool, best_score = tool, score

    if best_score == 0:
        lowered = filename.lower()
        for tool in ALL_SEC_TOOLS:
            if tool.split()[0].lower() in lowered:
                return tool
        return None

    return best_tool


def discover_scanner_files(root):
    by_tool = defaultdict(list)
    for csv_path in root.rglob("*.csv"):
        try:
            header = pd.read_csv(csv_path, nrows=0).columns
        except Exception as exc:
            data_issues.append(f"Could not read header of {csv_path.name}: {exc}")
            continue

        tool = detect_scanner_type(header, csv_path.name)
        if tool is None:
            data_issues.append(f"Could not determine scanner type for {csv_path.name}; skipping.")
            continue

        by_tool[tool].append(csv_path)

    for tool in by_tool:
        by_tool[tool].sort(key=lambda p: p.stat().st_mtime, reverse=True)

    return by_tool


def select_files_for_tool(tool, candidates):
    if len(candidates) == 1:
        return candidates

    print(f"\nMultiple {tool} CSV files were found:")
    for i, path in enumerate(candidates):
        mtime = datetime.fromtimestamp(path.stat().st_mtime).strftime("%m/%d/%Y %I:%M %p")
        print(f"{i + 1}. {path.name}  (modified {mtime})")

    if ask_yes_no(f"Use only the most recently modified {tool} file?", default="y"):
        return [candidates[0]]

    raw = input('Enter numbers to include, separated by commas (e.g. "1,2"): ').strip()
    try:
        picks = sorted({int(x.strip()) - 1 for x in raw.split(",") if x.strip()})
        chosen = [candidates[i] for i in picks if 0 <= i < len(candidates)]
        return chosen or [candidates[0]]
    except ValueError:
        return [candidates[0]]


def read_csv_defensively(path):
    for encoding in ("utf-8", "latin1"):
        try:
            df = pd.read_csv(path, encoding=encoding)
            break
        except UnicodeDecodeError:
            continue
        except pd.errors.EmptyDataError:
            data_issues.append(f"{path.name} is empty.")
            return pd.DataFrame()
        except pd.errors.ParserError as exc:
            data_issues.append(f"{path.name} is malformed: {exc}")
            return pd.DataFrame()
    else:
        data_issues.append(f"{path.name} could not be decoded with utf-8 or latin1.")
        return pd.DataFrame()

    before = len(df)
    df = df.dropna(how="all")
    if len(df) != before:
        data_issues.append(f"{path.name}: dropped {before - len(df)} fully blank row(s).")

    return df


def load_dataset(tool, paths):
    frames = [read_csv_defensively(p) for p in paths]
    frames = [f for f in frames if len(f) > 0]
    if not frames:
        return None
    df = pd.concat(frames, ignore_index=True) if len(frames) > 1 else frames[0]

    if "Severity" in df.columns:
        df["Severity"] = df["Severity"].astype(str).str.strip().str.title()
    if "severity" in df.columns:
        df["severity"] = df["severity"].astype(str).str.strip().str.title()
    if "isd_severity" in df.columns:
        df["isd_severity"] = df["isd_severity"].astype(str).str.strip().str.title()

    return df


def load_all_datasets():
    print("\nScanning for CSV exports...")
    discovered = discover_scanner_files(VULN_DATA_DIR)
    datasets = {}

    for tool in ALL_SEC_TOOLS:
        candidates = discovered.get(tool, [])
        if not candidates:
            print(f"INFO: No {tool} data found under {VULN_DATA_DIR}; skipping {tool}.")
            datasets[tool] = None
            continue

        chosen = select_files_for_tool(tool, candidates)
        print(f"INFO: Using {tool} file(s): {', '.join(p.name for p in chosen)}")
        datasets[tool] = load_dataset(tool, chosen)

    return datasets


def classify_timeframe_status(row, tool):
    if tool in ("SonarQube", "Defender for Cloud"):
        cutoff = 30
    else:
        cutoff = USDA_DR_TIMEFRAMES.get(str(row.get("Severity", "")).lower())

    if cutoff is None:
        return "Within Permitted Remediation Timeframes"

    if tool == "Nessus":
        age = row.get("Age On Network", 0)
        age = 0 if pd.isnull(age) else age
        if age > cutoff:
            return "Outside Permitted Remediation Timeframes"
        due_date_raw = row.get("Department_Due_Date")
        if pd.notnull(due_date_raw):
            try:
                due_date = datetime.strptime(str(due_date_raw).split("\n")[0], "%m/%d/%Y").date()
                if TODAY > due_date:
                    return "Outside Permitted Remediation Timeframes"
            except ValueError:
                data_issues.append(f"Nessus row has unparseable Department_Due_Date: {due_date_raw!r}")
        return "Within Permitted Remediation Timeframes"

    if tool == "Invicti":
        age = row.get("Vuln_Age", 0)
        age = 0 if pd.isnull(age) else age
        return "Within Permitted Remediation Timeframes" if age < cutoff else "Outside Permitted Remediation Timeframes"

    if tool == "SonarQube":
        created = pd.to_datetime(row.get("creationDate"), errors="coerce", utc=True)
        if pd.isnull(created):
            return "Within Permitted Remediation Timeframes"
        age_days = (pd.Timestamp.now(tz="UTC") - created).days
        return "Outside Permitted Remediation Timeframes" if age_days >= cutoff else "Within Permitted Remediation Timeframes"

    if tool == "Defender for Cloud":
        first_seen = pd.to_datetime(row.get("firstEvaluationDate"), errors="coerce", utc=True)
        if pd.isnull(first_seen):
            return "Within Permitted Remediation Timeframes"
        age_days = (pd.Timestamp.now(tz="UTC") - first_seen).days
        return "Outside Permitted Remediation Timeframes" if age_days >= cutoff else "Within Permitted Remediation Timeframes"

    return "Within Permitted Remediation Timeframes"


def is_kev(row, tool):
    if tool == "Nessus":
        return pd.notnull(row.get("Department_Due_Date"))
    return False


@dataclass
class ToolResult:
    tool: str
    intro: str
    outline: list = field(default_factory=list)
    total_findings: int = 0
    overdue_findings: int = 0
    severity_counts: dict = field(default_factory=dict)
    groups: list = field(default_factory=list)


def build_severity_summary_clause(counts, order):
    parts = [f"{counts[s]} {s}" for s in order if counts.get(s)]
    if not parts:
        return ""
    if len(parts) == 1:
        return f" ({parts[0]})"
    if len(parts) == 2:
        return f" ({' and '.join(parts)})"
    return f" ({', '.join(parts[:-1])}, and {parts[-1]})"


def render_tool_outline(df, group_field, vuln_name_col, severity_col, responsibility_col, first_seen_col, finding_type_col=None, link_col=None):
    outline = []
    groups = df[group_field].dropna().unique() if group_field in df.columns else ["Unknown"]

    for group_value in groups:
        group_df = df[df[group_field] == group_value] if group_field in df.columns else df
        if len(group_df) == 0:
            continue

        scan_date = safe_date(group_df[first_seen_col], "%m/%d/%Y %I:%M:%S %p") if first_seen_col in group_df.columns else "Unknown"
        outline.append({"level": "group", "text": f"{group_value} | Scan results from {scan_date} ET"})

        for timeframe in ("Outside Permitted Remediation Timeframes", "Within Permitted Remediation Timeframes"):
            timeframe_df = group_df[group_df["Remediation Status"] == timeframe]
            if len(timeframe_df) == 0:
                continue

            type_counts = {}
            if finding_type_col and finding_type_col in timeframe_df.columns:
                for ftype in timeframe_df[finding_type_col].dropna().unique():
                    type_counts[ftype] = len(timeframe_df[timeframe_df[finding_type_col] == ftype])
                label = "; ".join(f"{n} {plural(t, n)}" for t, n in type_counts.items())
            else:
                label = f"{len(timeframe_df)} {plural('Vulnerability', len(timeframe_df))}"

            outline.append({"level": "timeframe", "text": f"{timeframe} | {label}:"})

            if responsibility_col and responsibility_col in timeframe_df.columns:
                responsibilities = list(in_order(timeframe_df[responsibility_col].dropna().unique(), RESPONSIBILITY_ORDER))
            else:
                responsibilities = ["Application Team"]

            for resp in responsibilities:
                resp_df = timeframe_df[timeframe_df[responsibility_col] == resp] if responsibility_col in timeframe_df.columns else timeframe_df
                if len(resp_df) == 0:
                    continue

                outline.append({"level": "responsibility", "text": f"Responsibility of {resp} | {len(resp_df)} {plural('Vulnerability', len(resp_df))}:"})

                severity_keys = list(in_order([str(v).lower() for v in resp_df[severity_col].dropna().unique()], SEVERITY_ORDER))
                for severity in severity_keys:
                    severity_df = resp_df[resp_df[severity_col].astype(str).str.lower() == severity]
                    if len(severity_df) == 0:
                        continue

                    outline.append({
                        "level": "severity",
                        "text": f"{len(severity_df)} {severity.title()} Severity {plural('Vulnerability', len(severity_df))}:",
                    })

                    for vuln_name in sorted(severity_df[vuln_name_col].dropna().unique(), key=lambda x: str(x).casefold()):
                        vuln_df = severity_df[severity_df[vuln_name_col] == vuln_name]
                        qty = len(vuln_df)
                        first_seen_text = safe_date(vuln_df[first_seen_col]) if first_seen_col and first_seen_col in vuln_df.columns else None
                        kev_flag = "kev" in vuln_df.columns and vuln_df["kev"].any()

                        prefix = f"{qty} {plural('Instance', qty)} of "
                        suffix = f" - Present since {first_seen_text}" if first_seen_text else ""
                        link = None
                        if link_col and link_col in vuln_df.columns:
                            link_values = vuln_df[link_col].dropna().unique()
                            link = link_values[0] if len(link_values) else None

                        outline.append({
                            "level": "vuln",
                            "text": f"{prefix}{str(vuln_name).replace(chr(59), '')}{suffix}",
                            "prefix": prefix,
                            "name": str(vuln_name).replace(chr(59), ""),
                            "suffix": suffix,
                            "link": link,
                            "kev": bool(kev_flag),
                        })

        outline.append({"level": "blank", "text": ""})

    return outline


def analyze_tool(tool, df, app_preferred_name, book):
    field = SCANNER_APP_FIELD[tool]
    if df is None:
        return ToolResult(tool, intro="")

    if app_preferred_name.lower() == "all":
        filtered = df.copy()
    elif field in df.columns:
        mask = df[field].apply(lambda n: belongs_to_app(n, app_preferred_name, book))
        filtered = df[mask].copy()
    else:
        data_issues.append(f"{tool} data has no {field!r} column to filter by application.")
        filtered = df.iloc[0:0].copy()

    if len(filtered) == 0:
        label = {"Nessus": "assets", "Invicti": "websites", "SonarQube": "codebases", "Defender for Cloud": "assets"}[tool]
        intro = (
            f"The {tool} tool identified 0 vulnerabilities within {app_preferred_name} {label} "
            f"(as of {TODAY.strftime('%m/%d/%Y')})."
        )
        return ToolResult(tool, intro=intro)

    filtered["Remediation Status"] = filtered.apply(classify_timeframe_status, axis=1, tool=tool)
    filtered["kev"] = filtered.apply(is_kev, axis=1, tool=tool)

    severity_col = "isd_severity" if tool == "SonarQube" else "severity" if tool == "Defender for Cloud" else "Severity"
    vuln_name_col = {
        "Nessus": "Vulnerability Name",
        "Invicti": "Title",
        "SonarQube": "message",
        "Defender for Cloud": "recommendationDisplayName",
    }[tool]
    responsibility_col = "Responsibility" if "Responsibility" in filtered.columns else None
    first_seen_col = {
        "Nessus": "First Discovered",
        "Invicti": "VulnerabilityOpenDate",
        "SonarQube": "creationDate",
        "Defender for Cloud": "firstEvaluationDate",
    }[tool]
    finding_type_col = "FindingType" if tool == "SonarQube" else None

    for required_col in (severity_col, vuln_name_col):
        if required_col not in filtered.columns:
            data_issues.append(f"{tool} data is missing expected column {required_col!r}; treating as Unknown.")
            filtered[required_col] = "Unknown"
    if first_seen_col not in filtered.columns:
        first_seen_col = None

    if tool == "SonarQube" and "resolution" in filtered.columns:
        filtered = filtered[filtered["resolution"].isna()]

    if tool == "Defender for Cloud" and "state" in filtered.columns:
        resolved_states = {"healthy", "resolved", "notapplicable"}
        filtered = filtered[~filtered["state"].astype(str).str.lower().isin(resolved_states)]

    if len(filtered) == 0:
        label = {"Nessus": "assets", "Invicti": "websites", "SonarQube": "codebases", "Defender for Cloud": "assets"}[tool]
        intro = (
            f"The {tool} tool identified 0 vulnerabilities within {app_preferred_name} {label} "
            f"(as of {TODAY.strftime('%m/%d/%Y')})."
        )
        return ToolResult(tool, intro=intro)

    severity_counts = {
        s: len(filtered[filtered[severity_col].astype(str).str.lower() == s])
        for s in SEVERITY_ORDER
        if len(filtered[filtered[severity_col].astype(str).str.lower() == s])
    }

    total = len(filtered)
    overdue = len(filtered[filtered["Remediation Status"] == "Outside Permitted Remediation Timeframes"])
    scan_date = safe_date(filtered[first_seen_col], "%m/%d/%Y %I:%M:%S %p") if first_seen_col in filtered.columns else TODAY.strftime("%m/%d/%Y")

    tool_labels = {
        "Nessus": "The Tenable Nessus tool-used for infrastructure and network vulnerability scanning",
        "Invicti": "The Invicti tool-used for dynamic application security testing (DAST)",
        "SonarQube": "The SonarQube tool-used for static application security testing (SAST)",
        "Defender for Cloud": "The Defender for Cloud tool-used for cloud infrastructure and network vulnerability scanning",
    }

    if tool == "SonarQube" and "FindingType" in filtered.columns:
        vulns_df = filtered[filtered["FindingType"].astype(str).str.lower() == "vulnerability"]
        hotspots_df = filtered[filtered["FindingType"].astype(str).str.lower() == "hotspot"]
        vuln_severity_counts = {
            s.title(): len(vulns_df[vulns_df[severity_col].astype(str).str.lower() == s])
            for s in SEVERITY_ORDER
            if len(vulns_df[vulns_df[severity_col].astype(str).str.lower() == s])
        }
        hotspot_severity_counts = {
            s.title(): len(hotspots_df[hotspots_df[severity_col].astype(str).str.lower() == s])
            for s in SEVERITY_ORDER
            if len(hotspots_df[hotspots_df[severity_col].astype(str).str.lower() == s])
        }
        vuln_clause = build_severity_summary_clause(vuln_severity_counts, [s.title() for s in SEVERITY_ORDER])
        hotspot_clause = build_severity_summary_clause(hotspot_severity_counts, [s.title() for s in SEVERITY_ORDER])

        if len(vulns_df) == 0:
            intro = f"{tool_labels[tool]}-identified {len(hotspots_df)} security {plural('hotspot', len(hotspots_df))}{hotspot_clause}"
        else:
            intro = f"{tool_labels[tool]}-identified {len(vulns_df)} {plural('vulnerability', len(vulns_df))}{vuln_clause}"
            if len(hotspots_df) > 0:
                intro += f" and {len(hotspots_df)} security {plural('hotspot', len(hotspots_df))}{hotspot_clause}"
        intro += f" within {app_preferred_name} repositories (scan results from {scan_date} ET)."
    else:
        intro = f"{tool_labels[tool]}-identified {total} {plural('vulnerability', total)}"
        intro += build_severity_summary_clause({s.title(): c for s, c in severity_counts.items()}, [s.title() for s in SEVERITY_ORDER])
        intro += f" within {app_preferred_name} assets (scan results from {scan_date} ET)."

    link_col = "azurePortalRecommendationLink" if tool == "Defender for Cloud" else None
    outline = render_tool_outline(filtered, field, vuln_name_col, severity_col, responsibility_col, first_seen_col, finding_type_col, link_col)
    groups = list(filtered[field].dropna().unique()) if field in filtered.columns else []

    return ToolResult(tool, intro=intro, outline=outline, total_findings=total, overdue_findings=overdue, severity_counts=severity_counts, groups=groups)


@dataclass
class CRInfo:
    cr_number: str = ""
    proposed_change_summary: str = ""
    change_type: str = ""
    request_date: str = ""
    due_date: str = ""
    categorization_level: str = ""
    hva: str = ""
    isd_poc: str = ""
    fisma_boundary: str = ""
    ato_expiration: str = ""
    is_emergency: bool = False
    network_rules: list = field(default_factory=list)
    decommission_date: str = ""
    decommission_ticket: str = ""
    decommission_environment: str = ""


CHANGE_TYPES = ["Release", "Firewall", "Configuration", "Infrastructure", "Server Build", "Decommissioning", "Emergency", "Other"]
CATEGORIZATION_LEVELS = ["Low", "Moderate", "High"]


def collect_cr_info():
    print(f"\n{BOLD}{UNDERLINE}CR Information{END}")
    info = CRInfo()
    info.cr_number = ask("CCB Change Request (CR) number")
    info.proposed_change_summary = ask('Proposed Change Summary (e.g. "AppName-Production FY26 Release 4")')
    info.change_type = ask_choice("Change Type:", CHANGE_TYPES)
    info.request_date = ask("Request Date (MM/DD/YYYY)", TODAY.strftime("%m/%d/%Y"))
    info.due_date = ask("Planned Deployment Date / Due Date (MM/DD/YYYY)")
    info.categorization_level = ask_choice("Current System Categorization Level:", CATEGORIZATION_LEVELS)
    info.hva = "Yes" if ask_yes_no("Is this a High Value Asset (HVA)?", default="n") else "No"
    info.isd_poc = ask("ISD POC(s) for this SIA")
    info.fisma_boundary = ask("FISMA ATO Boundary")
    info.ato_expiration = ask("ATO Expiration Date (MM/DD/YYYY)")
    info.is_emergency = ask_yes_no("Is this an emergency CR?", default="n")

    if info.change_type == "Firewall" and ask_yes_no("Enter network firewall rule details?", default="y"):
        while True:
            rule = {
                "local_function": ask("Local Server Function"),
                "local_env": ask("Local Server Environment"),
                "local_hostname": ask("Local Hostname"),
                "local_ip": ask("Local IP Address"),
                "remote_hostname": ask("Remote Hostname"),
                "remote_ip": ask("Remote IP Address"),
                "port": ask("Port"),
                "protocol": ask("Protocol (TCP/UDP/ICMP)"),
                "direction": ask("Inbound or Outbound"),
                "reason": ask("Reason"),
            }
            info.network_rules.append(rule)
            if not ask_yes_no("Add another network rule?", default="n"):
                break

    if info.change_type == "Decommissioning":
        info.decommission_date = ask("Decommission Date (MM/DD/YYYY)")
        info.decommission_ticket = ask("Decommission Ticket #")
        info.decommission_environment = ask("Environment (e.g., DISC PaaS, Azure, AWS)")

    return info


def derive_isd_analysis(info, tool_results, applicable_tools):
    if not applicable_tools:
        return f"ISD has identified no security impacts from this change request. There are no vulnerability scanning tools related to this change request."

    tools_with_findings = [t for t in applicable_tools if tool_results[t].total_findings > 0]
    tools_overdue = [t for t in applicable_tools if tool_results[t].overdue_findings > 0]

    if not tools_with_findings:
        return (
            f"ISD has identified no security impacts from this change request. "
            f"There are no outstanding vulnerabilities identified by the following vulnerability scanning tool(s): {', '.join(applicable_tools)}."
        )

    impact_clause = "positive" if not tools_overdue else ""
    lead = "ISD has identified positive security impacts from this" if impact_clause else "ISD has identified security impacts from this"
    text = (
        f"{lead} change request. There are outstanding vulnerabilities identified by the following vulnerability "
        f"scanning tool(s): {', '.join(tools_with_findings)}."
    )
    return text


def derive_recommendation(tool_results, applicable_tools):
    tools_overdue = [t for t in applicable_tools if tool_results[t].overdue_findings > 0]
    critical_overdue = any(
        tool_results[t].severity_counts.get("critical", 0) > 0 and tool_results[t].overdue_findings > 0
        for t in applicable_tools
    )
    if critical_overdue:
        return "Conditionally Approve", "Overdue critical-severity findings are present; conditions require prioritized remediation."
    return "Conditionally Approve", "Standard remediation-timeframe and compliance conditions apply to nearly every CR."


def derive_conditions(info, tool_results, applicable_tools):
    conditions = []
    tools_overdue = [t for t in applicable_tools if tool_results[t].overdue_findings > 0]

    if tools_overdue:
        conditions.append(("text", "Prioritize the delayed remediation of overdue vulnerabilities based on risk posed and severity score."))
    if applicable_tools:
        conditions.append(("link", "Remediate vulnerabilities within permitted remediation timeframes in accordance with ", "DR 3530-006", "."))
        conditions.append(("text", "Make certain that vulnerabilities are remediated within the permitted remediation timeframes going forward:"))
        conditions.append(("subtext", "Critical vulnerabilities must be remediated in 14 days."))
        conditions.append(("subtext", "High, Medium, and Low vulnerabilities must be remediated within 30 days."))

    if info.change_type == "Firewall":
        conditions.insert(0, ("link", "Follow the firewall guidelines in accordance with ", "DR 3530-007", "."))
        conditions.insert(1, ("subtext", "Require Encryption using FIPS 140-2/140-3 validated cryptographic modules with the strongest cipher strength (e.g., AES-256 instead of DES or AES-128)."))
        conditions.insert(2, ("subtext", "Implement secure authentication for the application to the extent that is technically feasible (e.g., complex randomly generated API keys or PKI authentication)."))

    if info.change_type == "Server Build":
        conditions.append(("text", "The application team must submit one or more new CRs that include a decommissioning checklist when they are ready to decommission any old servers."))
        conditions.append(("text", "The application team must onboard the new server(s) to USDA OCIO and FNA enterprise security tools, including Splunk and Tenable Nessus."))
        conditions.append(("text", "The application team must work with these POCs for security tool onboarding:"))
        conditions.append(("subtext", "ISD Splunk POCs - Celeste Huang and Hunter Rowlette"))
        conditions.append(("subtext", "ISD and OCIO-CPOC Tenable/Vulnerability Management POCs"))
        conditions.append(("subtext", "ISD - Udhayvir Goraya and CPOC - Mike Fields"))

    if info.change_type == "Decommissioning":
        conditions.append(("text", "The application team must notify the ISD inventory POC (Udhayvir Goraya) once the decommissioning has been completed."))
        conditions.append(("text", "This notification must indicate the:"))
        conditions.append(("subtext", "Application name"))
        conditions.append(("subtext", "FQDNs and IP addresses of server(s)/resource(s) to decommission"))
        conditions.append(("subtext", f"Decommission date: {info.decommission_date or 'TBD'}"))
        conditions.append(("subtext", f"Ticket #: {info.decommission_ticket or 'TBD'}"))
        conditions.append(("subtext", f"Environment: {info.decommission_environment or 'TBD'}"))

    return conditions


def derive_nist_controls(info, applicable_tools):
    controls = []
    if applicable_tools:
        controls.append(("Risk Assessment (RA-5)", "Vulnerability Monitoring and Scanning", "Critical vulnerabilities must be remediated within 14 days\nHigh, Medium, and Low vulnerabilities must be remediated within 30 days"))
    if info.change_type == "Firewall":
        controls.append(("System and Communications Protection (SC-8)", "Transmission Confidentiality and Integrity", "Require encryption using FIPS 140-2/140-3 validated cryptographic modules"))
        controls.append(("Identification and Authentication (IA-5)", "Authenticator Management", "Implement secure authentication for the application"))
    if info.change_type in ("Server Build", "Decommissioning"):
        controls.append(("Configuration Management (CM-2)", "Baseline Configuration", "Requested updates to applicable configuration baseline"))
        controls.append(("Configuration Management (CM-8)", "System Component Inventory", "Notify inventory POCs once decommissioning has been completed" if info.change_type == "Decommissioning" else "Notify inventory POCs once the new server(s) have been onboarded"))
    return controls


def derive_risk_management_summary(tool_results, applicable_tools):
    any_findings = any(tool_results[t].total_findings > 0 for t in applicable_tools)
    return {
        "Is the technical lead/project lead aware of potential security-related issues/challenges?": "Yes",
        "Have components and/or software been scanned for vulnerabilities / baseline compliance?": "Yes" if applicable_tools else "No",
        "Are there any known vulnerabilities based on the information provided in the change request?": "Yes" if any_findings else "No",
        "Were any privacy/PII concerns identified based on the information provided in the change request?": None,
        "Were any record management concerns identified based on the information provided in the change request?": None,
    }


def derive_security_observations(info, tool_results, applicable_tools):
    observations = []
    for rule in info.network_rules:
        if rule.get("local_ip") and rule.get("remote_ip"):
            observations.append(
                f"The source IP address of {rule['local_ip']} communicates with the destination IP address of {rule['remote_ip']} "
                f"over port {rule.get('port', 'Unknown')}/{rule.get('protocol', 'Unknown')} ({rule.get('direction', 'Unknown')})."
            )
    for tool in applicable_tools:
        result = tool_results[tool]
        for entry in result.outline:
            if entry.get("kev"):
                observations.append(f"{tool}: a Known Exploited Vulnerability (KEV) is present - {entry['text']}")
    return observations


def derive_firewall_guidance(info):
    if info.change_type != "Firewall":
        return []
    return [
        (1, "Firewall rules"),
        (2, "FNS-833 (network firewall rules) & FNS-904 (host-based firewall rules), as applicable"),
        (2, "Identify the resources associated with the IP addresses/ranges in the FNS-833 & FNS-904 form"),
        (2, "Identify the IANA-registered service names for TCP/UDP ports in the FNS-833 & FNS-904 form"),
        (3, "TCP/UDP 0-1023 - System Ports"),
        (3, "TCP/UDP 1024-49151 - User Ports"),
        (3, "TCP/UDP 49152-65535 - Dynamic, Private, or Ephemeral Ports"),
        (2, "Identify any specific (such as vendor) use case for the TCP/UDP ports in the FNS-833 & FNS-904 form"),
    ]


def detect_missing_information(info, applicable_tools):
    missing = []
    if not info.due_date:
        missing.append("What is the planned deployment/due date for this CR?")
    if not info.fisma_boundary:
        missing.append("What is the FISMA ATO Boundary for this application?")
    if not info.ato_expiration:
        missing.append("What is the current ATO expiration date for this application?")
    if not applicable_tools and info.change_type not in ("Firewall", "Decommissioning"):
        missing.append(
            "No scanner CSV exports were found for this application. Confirm no security tools are "
            "applicable, or provide the missing export(s)."
        )
    return missing


def draft_missing_info_email(app_name, cr_info, missing_questions):
    if not missing_questions:
        return None

    lines = [
        f"Subject: Information Needed for SIA - {app_name} CR#{cr_info.cr_number or '[CR NUMBER]'}",
        "",
        "Hello,",
        "",
        f"To finish the Security Impact Analysis for {app_name} CR#{cr_info.cr_number or '[CR NUMBER]'}, "
        "ISD needs a bit more information:",
        "",
    ]
    lines.extend(f"  - {q}" for q in missing_questions)
    lines.extend(["", "Thank you,", "ISD Cybersecurity Programs Branch"])

    email_text = "\n".join(lines)
    email_path = OUTPUT_DIR / f"missing_info_email_{app_name.replace(' ', '-')}.txt"
    email_path.write_text(email_text, encoding="utf-8")
    return email_path


@dataclass
class SIAContent:
    app_name: str
    cr_info: CRInfo
    applicable_tools: list
    tool_results: dict
    recommendation: str
    recommendation_rationale: str
    isd_analysis: str
    observations: list
    firewall_guidance: list
    conditions: list
    nist_controls: list
    risk_management: dict


def build_sia_content(app_name, cr_info, applicable_tools, tool_results):
    recommendation, rationale = derive_recommendation(tool_results, applicable_tools)
    return SIAContent(
        app_name=app_name,
        cr_info=cr_info,
        applicable_tools=applicable_tools,
        tool_results=tool_results,
        recommendation=recommendation,
        recommendation_rationale=rationale,
        isd_analysis=derive_isd_analysis(cr_info, tool_results, applicable_tools),
        observations=derive_security_observations(cr_info, tool_results, applicable_tools),
        firewall_guidance=derive_firewall_guidance(cr_info),
        conditions=derive_conditions(cr_info, tool_results, applicable_tools),
        nist_controls=derive_nist_controls(cr_info, applicable_tools),
        risk_management=derive_risk_management_summary(tool_results, applicable_tools),
    )


def present_review(content):
    print(f"\n{BOLD}{UNDERLINE}Pre-Generation Review{END}")
    print(f"Application: {content.app_name}")
    print(f"CR Number: {content.cr_info.cr_number}")
    print(f"Change Type: {content.cr_info.change_type}")
    print(f"Applicable Scanners: {', '.join(content.applicable_tools) or 'None'}")

    for tool in content.applicable_tools:
        r = content.tool_results[tool]
        print(f"\n{tool}: {r.total_findings} finding(s), {r.overdue_findings} overdue")
        print(f"  {r.intro}")

    print(f"\nProposed ISD Recommendation: {content.recommendation}")
    print(f"  Rationale: {content.recommendation_rationale}")

    if content.observations:
        print(f"\nSecurity Observations:")
        for obs in content.observations:
            print(f"  - {obs}")

    print(f"\nImpacted NIST Controls:")
    for control, desc, status in content.nist_controls:
        print(f"  - {control}: {desc}")

    print(f"\nRisk Management Summary:")
    for question, answer in content.risk_management.items():
        print(f"  {question} {answer if answer is not None else '[unresolved]'}")

    if data_issues:
        print(f"\n{BOLD}Data Issues Detected:{END}")
        for issue in data_issues:
            print(f"  - {issue}")

    if analyst_flags:
        print(f"\n{BOLD}Analyst Attention Needed:{END}")
        for flagged in analyst_flags:
            print(f"  - {flagged}")


def resolve_open_items(content):
    for question in list(content.risk_management):
        if content.risk_management[question] is None:
            content.risk_management[question] = "Yes" if ask_yes_no(question, default="n") else "No"

    if not ask_yes_no(f"\nUse proposed ISD Recommendation of '{content.recommendation}'?", default="y"):
        content.recommendation = ask_choice("Select ISD Recommendation:", ["Approve", "Conditionally Approve", "Defer", "Unknown"])


def delete_paragraph(paragraph):
    p = paragraph._element
    p.getparent().remove(p)


def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    rpr.append(color)
    rpr.append(underline)
    run.append(rpr)
    text_el = OxmlElement("w:t")
    text_el.text = text
    run.append(text_el)
    hyperlink.append(run)

    paragraph._p.append(hyperlink)


def shade_cell(cell, hex_color):
    shading = OxmlElement("w:shd")
    shading.set(qn("w:val"), "clear")
    shading.set(qn("w:fill"), hex_color)
    cell._tc.get_or_add_tcPr().append(shading)


def add_two_col_table(doc, rows, header=None):
    table = doc.add_table(rows=0, cols=2)
    table.style = "Table Grid"
    if header:
        row = table.add_row()
        row.cells[0].text, row.cells[1].text = header
        for cell in row.cells:
            shade_cell(cell, "1F3B73")
            cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            cell.paragraphs[0].runs[0].font.bold = True
    for left, right in rows:
        row = table.add_row()
        row.cells[0].text = str(left)
        row.cells[1].text = str(right)
    return table


def add_section_banner(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.rows[0].cells[0]
    cell.text = text
    shade_cell(cell, "1F3B73")
    run = cell.paragraphs[0].runs[0]
    run.font.bold = True
    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_bold_underline_line(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.underline = True
    return p


RECOMMENDATION_COLORS = {
    "Approve": "A9D18E",
    "Conditionally Approve": "92D050",
    "Defer": "FF7C80",
    "Unknown": "D9D9D9",
}


def add_recommendation_banner(doc, recommendation):
    add_section_banner(doc, "ISD Recommendation")
    table = doc.add_table(rows=1, cols=1)
    cell = table.rows[0].cells[0]
    cell.text = recommendation
    shade_cell(cell, RECOMMENDATION_COLORS.get(recommendation, "D9D9D9"))
    cell.paragraphs[0].runs[0].font.bold = True
    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_outline_to_doc(doc, outline):
    level_style = {
        "group": None,
        "timeframe": "Heading 3",
        "responsibility": 1,
        "severity": 2,
        "vuln": 3,
    }
    for entry in outline:
        level = entry["level"]
        text = entry["text"]
        if level == "blank":
            doc.add_paragraph()
        elif level == "group":
            p = doc.add_paragraph()
            run = p.add_run(text)
            run.bold = True
            run.underline = True
        elif level == "timeframe":
            doc.add_heading(text.rstrip(":"), level=3)
        elif level == "vuln" and entry.get("link"):
            p = doc.add_paragraph(style=LIST_STYLES.get(level_style[level]))
            p.add_run(entry["prefix"])
            add_hyperlink(p, entry["name"], entry["link"])
            p.add_run(entry["suffix"])
        else:
            style_level = level_style[level]
            doc.add_paragraph(text, style=LIST_STYLES.get(style_level))


def add_conditions_to_doc(doc, conditions):
    for entry in conditions:
        kind = entry[0]
        if kind == "text":
            doc.add_paragraph(entry[1], style="List Bullet")
        elif kind == "subtext":
            doc.add_paragraph(entry[1], style="List Bullet 2")
        elif kind == "link":
            _, prefix, link_key, suffix = entry
            label, url = POLICY_LINKS[link_key]
            p = doc.add_paragraph(style="List Bullet")
            p.add_run(prefix)
            add_hyperlink(p, label, url)
            p.add_run(suffix)


def add_network_rules_table(doc, rules):
    if not rules:
        return
    headers = ["Local Function", "Local Env", "Local Hostname", "Local IP", "Remote Hostname", "Remote IP", "Port", "Protocol", "Direction", "Reason"]
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    for cell, header in zip(table.rows[0].cells, headers):
        cell.text = header
        shade_cell(cell, "1F3B73")
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    for rule in rules:
        row = table.add_row()
        values = [rule.get(k, "") for k in ("local_function", "local_env", "local_hostname", "local_ip", "remote_hostname", "remote_ip", "port", "protocol", "direction", "reason")]
        for cell, value in zip(row.cells, values):
            cell.text = str(value)


def render_outline_as_text(outline, indent="    "):
    lines = []
    depth_for_level = {"group": 0, "timeframe": 1, "responsibility": 2, "severity": 3, "vuln": 4}
    for entry in outline:
        level = entry["level"]
        if level == "blank":
            lines.append("")
            continue
        depth = depth_for_level.get(level, 0)
        prefix = indent * depth + ("- " if depth > 0 else "")
        if level == "vuln" and entry.get("link"):
            lines.append(f"{prefix}{entry['prefix']}{entry['name']}{entry['suffix']} ({entry['link']})")
        else:
            lines.append(f"{prefix}{entry['text']}")
    return lines


def render_conditions_as_text(conditions, indent="    "):
    lines = []
    for entry in conditions:
        kind = entry[0]
        if kind == "text":
            lines.append(f"- {entry[1]}")
        elif kind == "subtext":
            lines.append(f"{indent}- {entry[1]}")
        elif kind == "link":
            _, prefix, link_key, suffix = entry
            label, url = POLICY_LINKS[link_key]
            lines.append(f"- {prefix}{label}{suffix} ({url})")
    return lines


def generate_text_output(content):
    cr = content.cr_info
    lines = []
    lines.append("FNA OIT | ISD Cybersecurity Programs Branch")
    lines.append(f"CCB Change Request (CR)#{cr.cr_number} | Security Impact Analysis (SIA)")
    lines.append("")

    lines.append("=== CR INFORMATION ===")
    for label, value in [
        ("Proposed Change Summary", cr.proposed_change_summary),
        ("Change Type", cr.change_type),
        ("Request Date", cr.request_date),
        ("Planned Deployment Date (Due Date)", cr.due_date),
        ("Current System Categorization Level", cr.categorization_level),
        ("High Value Asset (HVA)", cr.hva),
        ("ISD POC(s) for this SIA", cr.isd_poc),
        ("FISMA ATO Boundary", cr.fisma_boundary),
        ("ATO Expiration Date", cr.ato_expiration),
    ]:
        lines.append(f"{label}: {value}")
    lines.append("")

    lines.append("=== DESCRIPTION OF PROPOSED CHANGES ===")
    lines.append(cr.proposed_change_summary or "No description provided.")
    if cr.network_rules:
        lines.append("")
        headers = ["Local Function", "Local Env", "Local Hostname", "Local IP", "Remote Hostname", "Remote IP", "Port", "Protocol", "Direction", "Reason"]
        lines.append(" | ".join(headers))
        for rule in cr.network_rules:
            values = [rule.get(k, "") for k in ("local_function", "local_env", "local_hostname", "local_ip", "remote_hostname", "remote_ip", "port", "protocol", "direction", "reason")]
            lines.append(" | ".join(str(v) for v in values))
    lines.append("")

    lines.append("=== ISD RECOMMENDATION ===")
    lines.append(content.recommendation)
    lines.append("")

    lines.append("=== ISD ANALYSIS: POTENTIAL CYBERSECURITY/PRIVACY ISSUES AND CHALLENGES ===")
    lines.append(content.isd_analysis)
    lines.append("")

    if content.observations or content.firewall_guidance:
        lines.append("ISD Security Observations:")
        for level, text in content.firewall_guidance:
            lines.append("    " * (level - 1) + f"- {text}")
        for obs in content.observations:
            lines.append(f"- {obs}")
        lines.append("")

    lines.append("=== SECURITY TOOL VULNERABILITY SUMMARIES ===")
    if not content.applicable_tools:
        lines.append("There are no Vulnerability Scanning Tools that are directly related to this change request.")
    for tool in content.applicable_tools:
        result = content.tool_results[tool]
        lines.append("")
        lines.append(f"{tool} Vulnerability Summary:")
        lines.append(result.intro)
        lines.append(f"For detailed information on {tool} vulnerabilities, please see the {tool} Vulnerability Instance Dashboard.")
        lines.append("")
        lines.extend(render_outline_as_text(result.outline))
    lines.append("")

    lines.append("=== DETAILED ISD RECOMMENDATION WITH CONDITIONS ===")
    lines.append(f"ISD recommends {content.recommendation.lower()} with the following conditions:")
    lines.extend(render_conditions_as_text(content.conditions))
    lines.append("")
    lines.append("Separate from the conditions of the CR recommendation, the application team must also comply with the following USDA and FNA requirements:")
    lines.append("- Application Teams should notify their Project Manager to inform FNA Leadership of any outages that occur in their Production environments. The following FNA Leadership POCs must be notified:")
    for poc in FNA_LEADERSHIP_POCS:
        lines.append(f"    - {poc}")
    for key in ("FNA DevOps", "DR 3545-003", "DR 3580-004"):
        label, url = POLICY_LINKS[key]
        lines.append(f"- {label} ({url})")
    lines.append("")

    lines.append("=== RISK MANAGEMENT SUMMARY ===")
    for question, answer in content.risk_management.items():
        lines.append(f"{question} {answer}")
    lines.append("")

    lines.append("=== IMPACTED NIST SP 800-53 CONTROLS ===")
    lines.append("NIST 800-53 Control | Description | Status")
    for control, desc, status in content.nist_controls:
        lines.append(f"{control} | {desc} | {status.replace(chr(10), '; ')}")

    text = "\n".join(lines)
    safe_app = content.app_name.replace(" ", "-").split("-")[0] if "-" in content.app_name else content.app_name.replace(" ", "-")
    app_folder = OUTPUT_DIR / safe_app
    app_folder.mkdir(exist_ok=True)
    cr_suffix = cr.cr_number or TODAY.strftime("%m-%d-%Y")
    outfile = app_folder / f"SIA_{safe_app}_CR{cr_suffix}.txt"
    outfile.write_text(text, encoding="utf-8")
    return outfile


def generate_document(content):
    doc = Document(TEMPLATE_PATH)
    if doc.paragraphs and not doc.paragraphs[0].text.strip():
        delete_paragraph(doc.paragraphs[0])

    doc.add_heading("FNA OIT | ISD Cybersecurity Programs Branch", level=0)
    doc.add_paragraph(f"CCB Change Request (CR)#{content.cr_info.cr_number} | Security Impact Analysis (SIA)")

    cr = content.cr_info
    add_two_col_table(doc, [
        ("Proposed Change Summary", cr.proposed_change_summary),
        ("Change Type", cr.change_type),
        ("Request Date", cr.request_date),
        ("Planned Deployment Date (Due Date)", cr.due_date),
        ("Current System Categorization Level", cr.categorization_level),
        ("High Value Asset (HVA)", cr.hva),
        ("ISD POC(s) for this SIA", cr.isd_poc),
        ("FISMA ATO Boundary", cr.fisma_boundary),
        ("ATO Expiration Date", cr.ato_expiration),
    ], header=("CR Information", "Details"))

    add_section_banner(doc, "Description of Proposed Changes")
    doc.add_paragraph(cr.proposed_change_summary or "No description provided.")
    add_network_rules_table(doc, cr.network_rules)

    add_recommendation_banner(doc, content.recommendation)

    add_section_banner(doc, "ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges")
    doc.add_paragraph(content.isd_analysis)

    if content.observations or content.firewall_guidance:
        add_bold_underline_line(doc, "ISD Security Observations:")
        for level, text in content.firewall_guidance:
            doc.add_paragraph(text, style=LIST_STYLES.get(level))
        for obs in content.observations:
            doc.add_paragraph(obs, style="List Bullet")

    add_section_banner(doc, "Security Tool Vulnerability Summaries")
    if not content.applicable_tools:
        doc.add_paragraph("There are no Vulnerability Scanning Tools that are directly related to this change request.")
    for tool in content.applicable_tools:
        result = content.tool_results[tool]
        add_bold_underline_line(doc, f"{tool} Vulnerability Summary:")
        doc.add_paragraph(result.intro)
        doc.add_paragraph(f"For detailed information on {tool} vulnerabilities, please see the {tool} Vulnerability Instance Dashboard.")
        add_outline_to_doc(doc, result.outline)

    add_section_banner(doc, "Detailed ISD Recommendation with Conditions")
    doc.add_paragraph(f"ISD recommends {content.recommendation.lower()} with the following conditions:")
    add_conditions_to_doc(doc, content.conditions)

    doc.add_paragraph("Separate from the conditions of the CR recommendation, the application team must also comply with the following USDA and FNA requirements:")
    doc.add_paragraph("Application Teams should notify their Project Manager to inform FNA Leadership of any outages that occur in their Production environments. The following FNA Leadership POCs must be notified:", style="List Bullet")
    for poc in FNA_LEADERSHIP_POCS:
        doc.add_paragraph(poc, style="List Bullet 2")
    for key in ("FNA DevOps", "DR 3545-003", "DR 3580-004"):
        label, url = POLICY_LINKS[key]
        p = doc.add_paragraph(style="List Bullet")
        add_hyperlink(p, label, url)

    add_section_banner(doc, "Risk Management Summary")
    add_two_col_table(doc, list(content.risk_management.items()))

    add_section_banner(doc, "Impacted NIST SP 800-53 Controls")
    table = doc.add_table(rows=1, cols=3)
    table.style = "Table Grid"
    for cell, header in zip(table.rows[0].cells, ["NIST 800-53 Control", "Description", "Status"]):
        cell.text = header
        shade_cell(cell, "ADD8E6")
        cell.paragraphs[0].runs[0].font.bold = True
    for control, desc, status in content.nist_controls:
        row = table.add_row()
        row.cells[0].text = control
        row.cells[1].text = desc
        row.cells[2].text = status

    safe_app = content.app_name.replace(" ", "-").split("-")[0] if "-" in content.app_name else content.app_name.replace(" ", "-")
    app_folder = OUTPUT_DIR / safe_app
    app_folder.mkdir(exist_ok=True)
    cr_suffix = content.cr_info.cr_number or TODAY.strftime("%m-%d-%Y")
    outfile = app_folder / f"SIA_{safe_app}_CR{cr_suffix}.docx"
    doc.save(outfile)
    return outfile


def main():
    book = load_alias_book(ALIASES_PATH)

    datasets = load_all_datasets()

    suggestions = audit_unmapped_identifiers(datasets, book)
    review_alias_suggestions(suggestions, book)

    print(f"\n{BOLD}{UNDERLINE}Application Identification{END}")
    app_name = ask("What application team submitted this change request (CR)? Name/acronym")
    resolved = book.resolve(app_name)
    if resolved:
        print(f"INFO: {app_name!r} resolved to preferred name {resolved!r}.")
        app_name = resolved
    else:
        print(f"WARNING: {app_name!r} is not a known application name or alias; using it as-is.")

    cr_info = collect_cr_info()

    tool_results = {}
    applicable_tools = []
    for tool in ALL_SEC_TOOLS:
        result = analyze_tool(tool, datasets.get(tool), app_name, book)
        tool_results[tool] = result
        if datasets.get(tool) is not None:
            applicable_tools.append(tool)

    content = build_sia_content(app_name, cr_info, applicable_tools, tool_results)

    missing_questions = detect_missing_information(cr_info, applicable_tools)
    email_path = draft_missing_info_email(app_name, cr_info, missing_questions)
    if email_path:
        print(f"\n{BOLD}Missing information detected.{END} A draft email was written to {email_path}")

    present_review(content)
    resolve_open_items(content)

    text_outfile = generate_text_output(content)
    print(f"\nWritten to {text_outfile.resolve()}")
    print("Copy the sections above into the SIA template.")

    if ask_yes_no("\nAlso generate a formatted Word document?", default="n"):
        docx_outfile = generate_document(content)
        print(f"Written to {docx_outfile.resolve()}")


if __name__ == "__main__":
    main()
