"""Build an SIA from scanner exports already on your computer.

Copy this one script anywhere. Put list_template.docx next to it the first time
you run it, and the script will set up the rest of its folders.
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import shutil
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any

try:
    import yaml
    from docx import Document
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
except ImportError as exc:
    raise SystemExit(
        "Missing dependency. Install with: pip install python-docx PyYAML"
    ) from exc


# The basic pieces we use for every scan


class SIAError(Exception):
    """Something went wrong that we can explain without a long traceback."""


class Scanner(str, Enum):
    NESSUS = "Nessus"
    INVICTI = "Invicti"
    SONARQUBE = "SonarQube"
    DEFENDER = "Microsoft Defender for Cloud"


class Timeframe(str, Enum):
    OUTSIDE = "Outside Permitted Remediation Timeframes"
    WITHIN = "Within Permitted Remediation Timeframes"
    UNKNOWN = "Remediation Timeframe Could Not Be Determined"


@dataclass(frozen=True)
class Finding:
    scanner: Scanner
    application: str
    asset: str
    name: str
    finding_type: str
    severity: str
    responsibility: str = "Application Team"
    first_seen: datetime | None = None
    last_seen: datetime | None = None
    source_id: str = ""
    url: str = ""
    metadata: dict[str, Any] = field(default_factory=dict, compare=False)
    timeframe: Timeframe | None = None


@dataclass(frozen=True)
class FindingGroup:
    scanner: Scanner
    asset: str
    timeframe: Timeframe
    responsibility: str
    severity: str
    finding_type: str
    name: str
    count: int
    first_seen: datetime | None
    last_seen: datetime | None


@dataclass
class CRContext:
    application: str
    cr_identifier: str = ""
    change_summary: str = ""
    recommendation: str = "Unknown"
    firewall_change: bool | None = None
    server_build: bool | None = None
    decommissioning: bool | None = None
    encryption_or_authentication: bool | None = None
    privacy_impact: bool | None = None
    records_impact: bool | None = None
    analyst_name: str = ""


# Things you may want to change

# Put your name here. You normally only need to change this one time.
your_name = "Nathan Luevano"

# Everything the script makes will stay in this folder next to the script.
# This means you can move the script somewhere else without fixing paths.
script_folder = Path(__file__).resolve().parent
sia_folder = script_folder / "SIA Program"
required_files_folder = sia_folder / "Required Files"
scan_data_folder = sia_folder / "Vulnerability Data"
finished_sia_folder = sia_folder / "Generated SIAs"
template_file = required_files_folder / "list_template.docx"
# Keep the alias list next to the script so it is easy to review and update.
aliases_file = script_folder / "app_aliases.yaml"

scanner_folders = {
    Scanner.NESSUS: scan_data_folder / "Nessus",
    Scanner.INVICTI: scan_data_folder / "Invicti",
    Scanner.SONARQUBE: scan_data_folder / "SonarQube",
    Scanner.DEFENDER: scan_data_folder / "Defender for Cloud",
}

# Update these here if the remediation rules or dashboard links ever change.
REMEDIATION_DAYS = {"Critical": 14, "High": 30, "Medium": 30, "Low": 30}
DASHBOARDS = {
    Scanner.NESSUS: "https://fnssplunk.usda.net/en-US/app/fncs_nessus_vulns/nessus_vulnerability_instance_metrics",
    Scanner.INVICTI: "https://fnssplunk.usda.net/en-US/app/fncs_netsparker_vulns/netsparker_vulnerability_instance_dashboard",
    Scanner.SONARQUBE: "https://fnssplunk.usda.net/en-US/app/fncs_nessus_vulns/sonarqube_dashboard",
    Scanner.DEFENDER: "https://portal.azure.com/#view/Microsoft_Azure_Security/SecurityMenuBlade/~/recommendations",
}
SCANNER_HEADINGS = {
    Scanner.NESSUS: "Tenable Nessus Vulnerability Summary:",
    Scanner.INVICTI: "Invicti Vulnerability Summary:",
    Scanner.SONARQUBE: "SonarQube Vulnerability Summary:",
    Scanner.DEFENDER: "Microsoft Defender for Cloud Vulnerability Summary:",
}
SCANNER_PURPOSES = {
    Scanner.NESSUS: "infrastructure and network vulnerability scanning",
    Scanner.INVICTI: "dynamic application security testing (DAST)",
    Scanner.SONARQUBE: "static application security testing (SAST)",
    Scanner.DEFENDER: "cloud security posture and workload protection",
}
TIMEFRAME_ORDER = {Timeframe.OUTSIDE: 0, Timeframe.WITHIN: 1, Timeframe.UNKNOWN: 2}
RESPONSIBILITY_ORDER = {"Application Team": 0, "Platform Owner": 1, "FNS Infrastructure Team": 2}
SEVERITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Unknown": 4}


# A little terminal color to make the results easier to skim

USE_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def color(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def show_heading(text: str) -> None:
    print(f"\n{color(text, '1;36')}")


def show_info(text: str) -> None:
    print(f"{color('INFO', '36')}: {text}")


def show_success(text: str) -> None:
    print(f"{color('OK', '1;32')}: {text}")


def show_warning(text: str) -> None:
    print(f"{color('WARNING', '1;33')}: {text}", file=sys.stderr)


def create_workspace() -> None:
    """Make the folders we need next to this copy of the script."""
    for folder in [required_files_folder, finished_sia_folder, *scanner_folders.values()]:
        folder.mkdir(parents=True, exist_ok=True)
    # If the Word template was dropped next to the script, file it for us.
    # app_aliases.yaml stays next to the script so there is only one copy to edit.
    nearby_template = script_folder / "list_template.docx"
    if nearby_template.exists() and not template_file.exists():
        shutil.copy2(nearby_template, template_file)


# Small cleanup helpers


def clean(value: object) -> str:
    return "" if value is None else str(value).strip()


def first(row: dict[str, str], *names: str) -> str:
    lookup = {str(key).strip().casefold(): value for key, value in row.items()}
    for name in names:
        value = clean(lookup.get(name.casefold()))
        if value:
            return value
    return ""


def parse_date(value: object) -> datetime | None:
    text = clean(value)
    if not text:
        return None
    for candidate in (text.replace("Z", "+00:00"), text.splitlines()[0]):
        try:
            parsed = datetime.fromisoformat(candidate)
            return parsed.replace(tzinfo=parsed.tzinfo or timezone.utc)
        except ValueError:
            pass
        for fmt in ("%m/%d/%Y", "%m/%d/%Y %H:%M:%S", "%Y-%m-%d", "%Y/%m/%d"):
            try:
                return datetime.strptime(candidate, fmt).replace(tzinfo=timezone.utc)
            except ValueError:
                continue
    return None


def normalize_severity(value: object) -> str:
    aliases = {
        "blocker": "Critical", "critical": "Critical", "crit": "Critical", "4": "Critical",
        "high": "High", "major": "High", "3": "High",
        "medium": "Medium", "moderate": "Medium", "minor": "Medium", "2": "Medium",
        "low": "Low", "info": "Low", "informational": "Low", "1": "Low", "0": "Low",
    }
    return aliases.get(clean(value).casefold(), "Unknown")


def normalize_application(value: object) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value).casefold())


def plural(noun: str, count: int) -> str:
    if count == 1:
        return noun
    if noun.casefold() == "vulnerability":
        return "Vulnerabilities" if noun[:1].isupper() else "vulnerabilities"
    return noun + "s"


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-") or "SIA"


def joined(values: list[str]) -> str:
    items = list(dict.fromkeys(value for value in values if value))
    if len(items) < 2:
        return "".join(items)
    if len(items) == 2:
        return " and ".join(items)
    return f"{', '.join(items[:-1])}, and {items[-1]}"


# Application name and alias matching


class MergingAliasLoader(yaml.SafeLoader):
    """Load the alias file without silently losing repeated app names."""

    repeated_names: list[str] = []


def merge_yaml_mappings(loader, node, deep=False):
    """Merge repeated YAML lists, such as the repeated Not Identified entry."""
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=True)
        value = loader.construct_object(value_node, deep=True)
        if key not in mapping:
            mapping[key] = value
            continue
        MergingAliasLoader.repeated_names.append(str(key))
        old_items = mapping[key] or []
        new_items = value or []
        if not isinstance(old_items, list) or not isinstance(new_items, list):
            raise SIAError(f"Repeated YAML entry {key!r} must contain alias lists.")
        mapping[key] = list(dict.fromkeys([*old_items, *new_items]))
    return mapping


MergingAliasLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    merge_yaml_mappings,
)


class ApplicationAliases:
    def __init__(self, path: Path):
        self.exact_lookup: dict[str, str] = {}
        self.lookup: dict[str, str] = {}
        self.preferred_names: set[str] = set()
        if not path.exists():
            raise SIAError(
                f"The required application alias file was not found: {path}. "
                "Keep app_aliases.yaml next to this script or use --aliases."
            )
        try:
            MergingAliasLoader.repeated_names = []
            raw = yaml.load(
                path.read_text(encoding="utf-8"),
                Loader=MergingAliasLoader,
            ) or {}
        except (OSError, yaml.YAMLError) as exc:
            raise SIAError(f"Could not read aliases from {path}: {exc}") from exc
        if not isinstance(raw, dict):
            raise SIAError(f"Aliases file must contain a mapping: {path}")
        if MergingAliasLoader.repeated_names:
            repeated = ", ".join(sorted(set(MergingAliasLoader.repeated_names), key=str.casefold))
            show_warning(f"Merged repeated app entries in app_aliases.yaml: {repeated}")
        for preferred, aliases in raw.items():
            if not isinstance(preferred, str) or not preferred.strip():
                raise SIAError("Every preferred application name in app_aliases.yaml must be text.")
            if aliases is not None and not isinstance(aliases, list):
                raise SIAError(f"Aliases for {preferred!r} must be a YAML list.")
            preferred = preferred.strip()
            self.preferred_names.add(preferred)
            for value in [preferred, *(aliases or [])]:
                if not isinstance(value, str) or not value.strip():
                    raise SIAError(f"Every alias under {preferred!r} must be non-empty text.")
                value = value.strip()
                exact_match = self.exact_lookup.get(value)
                if exact_match and exact_match != preferred:
                    raise SIAError(
                        f"Alias collision: {value!r} maps to both {exact_match!r} and {preferred!r}."
                    )
                self.exact_lookup[value] = preferred
                key = normalize_application(value)
                existing = self.lookup.get(key)
                if existing and existing != preferred:
                    raise SIAError(
                        f"Alias collision: {value!r} maps to both {existing!r} and {preferred!r}."
                    )
                self.lookup[key] = str(preferred)

    def resolve(self, value: object) -> str | None:
        """Try the YAML spelling first, then a safe punctuation/case cleanup."""
        text = clean(value)
        return self.exact_lookup.get(text) or self.lookup.get(normalize_application(text))


# Scanner CSV readers
# Each reader turns its export into the same simple finding format. That keeps
# the rest of the script from needing four copies of the same logic.


class Adapter:
    scanner: Scanner
    signatures: tuple[frozenset[str], ...] = ()
    required: frozenset[str] = frozenset()

    def recognizes(self, headers: set[str]) -> bool:
        folded = {header.casefold() for header in headers}
        return any(signature <= folded for signature in self.signatures)

    def validate(self, headers: set[str]) -> None:
        missing = sorted(self.required - {header.casefold() for header in headers})
        if missing:
            raise SIAError(f"{self.scanner.value} export is missing: {', '.join(missing)}")

    def parse(self, rows: list[dict[str, str]]) -> tuple[list[Finding], list[str]]:
        raise NotImplementedError


class NessusAdapter(Adapter):
    scanner = Scanner.NESSUS
    signatures = (frozenset({"application", "severity", "vulnerability name", "age on network"}),)
    required = frozenset({"application", "severity", "vulnerability name"})

    def parse(self, rows):
        findings, skipped = [], []
        for number, row in enumerate(rows, 2):
            app, name = first(row, "Application"), first(row, "Vulnerability Name", "Plugin Name")
            severity = normalize_severity(first(row, "Severity", "Risk"))
            if not app or not name or severity == "Unknown":
                skipped.append(f"row {number}: missing application/name or unknown severity")
                continue
            findings.append(Finding(
                self.scanner, app, first(row, "Asset", "DNS Name", "Host", "IP Address") or app,
                name, "Vulnerability", severity, first(row, "Responsibility") or "Application Team",
                parse_date(first(row, "First Discovered", "First Seen")),
                parse_date(first(row, "Last Observed", "Last Seen")),
                first(row, "Plugin ID", "Finding ID"), metadata={
                    "kev_due_date": first(row, "Department_Due_Date", "Department Due Date")
                },
            ))
        return findings, skipped


class InvictiAdapter(Adapter):
    scanner = Scanner.INVICTI
    signatures = (frozenset({"application", "websitename", "title", "vuln_age"}),)
    required = frozenset({"application", "websitename", "title", "severity"})

    def parse(self, rows):
        findings, skipped = [], []
        for number, row in enumerate(rows, 2):
            app, site, name = first(row, "Application"), first(row, "WebsiteName"), first(row, "Title")
            severity = normalize_severity(first(row, "Severity"))
            if not app or not site or not name or severity == "Unknown":
                skipped.append(f"row {number}: missing application/site/title or unknown severity")
                continue
            findings.append(Finding(
                self.scanner, app, site, name, "Vulnerability", severity,
                first_seen=parse_date(first(row, "VulnerabilityOpenDate", "FirstSeenDate")),
                last_seen=parse_date(first(row, "LastSeenDate")),
                source_id=first(row, "VulnerabilityId", "Id"), url=first(row, "URL", "Url"),
            ))
        return findings, skipped


class SonarQubeAdapter(Adapter):
    scanner = Scanner.SONARQUBE
    signatures = (frozenset({"project", "message", "creationdate", "findingtype"}),)
    required = frozenset({"project", "message", "creationdate", "findingtype"})

    def parse(self, rows):
        findings, skipped = [], []
        for number, row in enumerate(rows, 2):
            if first(row, "resolution"):
                continue
            project, name = first(row, "project"), first(row, "message")
            severity = normalize_severity(first(row, "isd_severity", "severity"))
            if not project or not name or severity == "Unknown":
                skipped.append(f"row {number}: missing project/message or unknown severity")
                continue
            kind = first(row, "FindingType", "type")
            findings.append(Finding(
                self.scanner, first(row, "Application") or project, project, name.replace(";", ""),
                "Security Hotspot" if "hotspot" in kind.casefold() else "Vulnerability", severity,
                first(row, "Responsibility") or "Application Team",
                parse_date(first(row, "creationDate")), parse_date(first(row, "updateDate")),
                first(row, "key", "id"), first(row, "url", "link"),
            ))
        return findings, skipped


class DefenderAdapter(Adapter):
    scanner = Scanner.DEFENDER
    signatures = (
        frozenset({"subscriptionname", "recommendationdisplayname", "severity", "firstevaluationdate"}),
        frozenset({"subscriptionname", "recommendationdisplayname", "severity", "assessmentfirsttime"}),
        frozenset({"subscriptionname", "recommendationdisplayname", "severity", "firstseen"}),
    )
    required = frozenset({"subscriptionname", "recommendationdisplayname", "severity"})

    def parse(self, rows):
        findings, skipped = [], []
        for number, row in enumerate(rows, 2):
            subscription = first(row, "subscriptionName")
            name = first(row, "recommendationDisplayName")
            severity = normalize_severity(first(row, "severity"))
            if not subscription or not name or severity == "Unknown":
                skipped.append(f"row {number}: missing subscription/recommendation or unknown severity")
                continue
            first_seen = first(row, "FirstEvaluationDate", "assessmentFirstTime", "firstSeen")
            findings.append(Finding(
                self.scanner, first(row, "Application", "applicationName") or subscription,
                subscription, name, "Recommendation", severity,
                first(row, "Responsibility", "owner") or "Application Team",
                parse_date(first_seen),
                parse_date(first(row, "statusChangeDate", "lastSeen", "assessmentLastTime")),
                first(row, "assessmentKey", "recommendationId", "resourceId"),
                first(row, "portalLink", "link"), metadata={
                    "resource": first(row, "resourceName", "resourceId", "asset")
                },
            ))
        return findings, skipped


ADAPTERS = (NessusAdapter(), InvictiAdapter(), SonarQubeAdapter(), DefenderAdapter())


# Finding, checking, and filing the CSV exports


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    for encoding in ("utf-8-sig", "latin-1"):
        try:
            with path.open("r", encoding=encoding, newline="") as handle:
                reader = csv.DictReader(handle)
                if not reader.fieldnames:
                    raise SIAError(f"CSV has no header row: {path}")
                return [header.strip() for header in reader.fieldnames], list(reader)
        except UnicodeDecodeError:
            continue
        except (OSError, csv.Error) as exc:
            raise SIAError(f"Could not read CSV {path}: {exc}") from exc
    raise SIAError(f"Could not decode CSV: {path}")


def classify_csv(path: Path) -> Adapter:
    headers, _ = read_csv(path)
    matches = [adapter for adapter in ADAPTERS if adapter.recognizes(set(headers))]
    if not matches:
        raise SIAError(f"Unsupported CSV schema: {path}")
    if len(matches) > 1:
        raise SIAError(
            f"Ambiguous CSV schema for {path}: " + ", ".join(a.scanner.value for a in matches)
        )
    matches[0].validate(set(headers))
    return matches[0]


def parse_csv(path: Path) -> tuple[Scanner, list[Finding], list[str]]:
    headers, rows = read_csv(path)
    adapter = classify_csv(path)
    adapter.validate(set(headers))
    findings, skipped = adapter.parse(rows)
    return adapter.scanner, findings, skipped


def discover_csvs(locations: list[Path]) -> tuple[list[Path], list[str]]:
    candidates: dict[Scanner, list[Path]] = defaultdict(list)
    rejected: list[str] = []
    seen: set[Path] = set()
    for location in locations:
        if not location.exists():
            continue
        paths = location.rglob("*.csv") if location.is_dir() else [location]
        for path in paths:
            path = path.resolve()
            if path in seen:
                continue
            seen.add(path)
            try:
                candidates[classify_csv(path).scanner].append(path)
            except SIAError as exc:
                rejected.append(str(exc))
    selected = []
    for scanner in Scanner:
        if candidates[scanner]:
            selected.append(max(candidates[scanner], key=lambda p: (p.stat().st_mtime, str(p).casefold())))
    return selected, rejected


def choose_csvs_with_dialog() -> list[Path]:
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        names = filedialog.askopenfilenames(
            title="Select scanner CSV exports", filetypes=[("CSV exports", "*.csv")]
        )
        root.destroy()
        return [Path(name) for name in names]
    except Exception as exc:
        raise SIAError(f"Could not open native file picker: {exc}. Use --files instead.") from exc


def choose_folder_with_dialog() -> Path | None:
    """Open a normal folder picker so you do not have to type a path."""
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        name = filedialog.askdirectory(title="Select a folder containing scanner CSV exports")
        root.destroy()
        return Path(name) if name else None
    except Exception as exc:
        raise SIAError(f"Could not open folder picker: {exc}. Use --data-dir instead.") from exc


def imported_filename(scanner: Scanner, source: Path) -> str:
    """Give a downloaded CSV a clean name based on its scanner and date."""
    scanner_name = slug(scanner.value).lower()
    timestamp = datetime.fromtimestamp(source.stat().st_mtime).strftime("%Y-%m-%d_%H%M%S")
    return f"{scanner_name}_{timestamp}.csv"


def import_exports(paths: list[Path]) -> list[Path]:
    """Sort selected CSVs into the right scanner folders."""
    imported: list[Path] = []
    seen: set[Scanner] = set()
    for source in paths:
        source = source.resolve()
        adapter = classify_csv(source)
        if adapter.scanner in seen:
            raise SIAError(f"More than one {adapter.scanner.value} export was selected. Select one per scanner.")
        seen.add(adapter.scanner)
        destination_dir = scanner_folders[adapter.scanner]
        destination = destination_dir / imported_filename(adapter.scanner, source)
        base_stem = destination.stem
        counter = 2
        while destination.exists() and not destination.samefile(source):
            destination = destination_dir / f"{base_stem}_{counter}.csv"
            counter += 1
        if source.parent == destination_dir.resolve():
            imported.append(source)
            show_info(f"{adapter.scanner.value}: already stored as {source.name}")
            continue
        shutil.copy2(source, destination)
        imported.append(destination.resolve())
        show_success(f"Imported {source.name} → {adapter.scanner.value}/{destination.name}")
    return imported


# Remediation dates and grouping


def apply_policy(findings: list[Finding], as_of: datetime | None = None) -> list[Finding]:
    now = as_of or datetime.now(timezone.utc)
    result = []
    for finding in findings:
        kev_due = parse_date(finding.metadata.get("kev_due_date"))
        if kev_due is not None:
            status = Timeframe.OUTSIDE if now > kev_due else Timeframe.WITHIN
        elif finding.first_seen is None or finding.severity not in REMEDIATION_DAYS:
            status = Timeframe.UNKNOWN
        else:
            age = (now - finding.first_seen.astimezone(timezone.utc)).total_seconds() / 86400
            status = Timeframe.OUTSIDE if age >= REMEDIATION_DAYS[finding.severity] else Timeframe.WITHIN
        result.append(replace(finding, timeframe=status))
    return result


def group_findings(findings: list[Finding]) -> list[FindingGroup]:
    grouped: dict[tuple, list[Finding]] = defaultdict(list)
    for finding in findings:
        key = (
            finding.scanner, finding.asset, finding.timeframe or Timeframe.UNKNOWN,
            finding.responsibility, finding.severity, finding.finding_type, finding.name,
        )
        grouped[key].append(finding)
    groups = []
    for key, items in grouped.items():
        first_dates = [item.first_seen for item in items if item.first_seen]
        last_dates = [item.last_seen for item in items if item.last_seen]
        groups.append(FindingGroup(*key, len(items), min(first_dates) if first_dates else None, max(last_dates) if last_dates else None))
    return sorted(groups, key=lambda group: (
        list(Scanner).index(group.scanner), group.asset.casefold(), TIMEFRAME_ORDER[group.timeframe],
        RESPONSIBILITY_ORDER.get(group.responsibility, 99), group.responsibility.casefold(),
        SEVERITY_ORDER.get(group.severity, 99), group.finding_type.casefold(), group.name.casefold(),
    ))


def dry_run_preview(findings: list[Finding]) -> str:
    counts = Counter(finding.scanner.value for finding in findings)
    lines = ["SIA dry-run preview", f"Findings: {len(findings)}", "Scanners:"]
    lines.extend(f"  {name}: {count}" for name, count in sorted(counts.items()))
    lines.append("Groups:")
    lines.extend(
        f"  {g.scanner.value} | {g.timeframe.value} | {g.responsibility} | {g.severity} | {g.name} | {g.count}"
        for g in group_findings(findings)
    )
    return "\n".join(lines)


# Wording used in the SIA


def analysis_text(context: CRContext, findings: list[Finding]) -> str:
    if context.recommendation.casefold().startswith("defer"):
        lead = "ISD has identified security impacts that must be addressed before the change can be recommended for approval."
    elif context.recommendation.casefold().startswith("approve"):
        lead = "ISD has not identified a significant adverse security impact caused by the proposed change based on the information reviewed."
    else:
        lead = "ISD has not recorded a final security recommendation for the proposed change."
    if findings:
        scanners = joined(sorted({finding.scanner.value for finding in findings}, key=str.casefold))
        return f"{lead} Outstanding findings were identified by {scanners}; those findings remain subject to applicable remediation requirements."
    return f"{lead} No outstanding scanner findings were present in the exports analyzed for this SIA."


def observation_text(context: CRContext, findings: list[Finding]) -> list[str]:
    rules: list[tuple[bool, str]] = [
        (context.firewall_change is True, "Firewall rules, ports, and services must be limited to the approved business function and reviewed under configuration-management procedures."),
        (context.server_build is True, "New or rebuilt servers must use an approved, hardened baseline configuration and be scanned before production deployment."),
        (context.decommissioning is True, "Decommissioned components must be removed from inventories, monitoring, access paths, and vulnerability-scanning scope."),
        (any(f.timeframe is Timeframe.OUTSIDE for f in findings), "Findings outside permitted remediation timeframes require prompt remediation or documented risk acceptance through the approved process."),
        (context.encryption_or_authentication is True, "Encryption and authentication changes must use agency-approved cryptography, secure key handling, and approved authenticator-management practices."),
    ]
    return [text for applies, text in rules if applies]


def recommendation_text(context: CRContext, findings: list[Finding]) -> list[str]:
    rules: list[tuple[bool, str]] = [
        (True, "Implement the change in accordance with approved USDA and FNS security policies, configuration-management procedures, and authorized system security documentation."),
        (context.server_build is True, "Document the approved baseline, inventory new components, and complete authenticated vulnerability scans before production use."),
        (context.decommissioning is True, "Confirm removal of decommissioned components from inventories, credentials, firewall rules, monitoring, backups, and scanner targets."),
        (context.firewall_change is True, "Document the business purpose, source, destination, protocol, port, owner, and review date for each firewall rule."),
        (any(f.timeframe is Timeframe.OUTSIDE for f in findings), "Remediate overdue findings before release when feasible; otherwise obtain documented risk acceptance with owners and target dates."),
    ]
    return [text for applies, text in rules if applies]


def impacted_controls(context: CRContext, findings: list[Finding]) -> list[str]:
    mappings: list[tuple[bool, str]] = [
        (context.server_build is True, "CM-2 Baseline Configuration"),
        (context.server_build is True or context.decommissioning is True, "CM-8 System Component Inventory"),
        (bool(findings), "RA-5 Vulnerability Monitoring and Scanning"),
        (context.encryption_or_authentication is True, "SC-8 Transmission Confidentiality and Integrity"),
        (context.encryption_or_authentication is True, "IA-5 Authenticator Management"),
    ]
    return [control for applies, control in mappings if applies]


# Filling in the Word template


def add_hyperlink(paragraph: Paragraph, text: str, url: str) -> None:
    rel = paragraph.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink, run, properties = OxmlElement("w:hyperlink"), OxmlElement("w:r"), OxmlElement("w:rPr")
    hyperlink.set(qn("r:id"), rel)
    color, underline = OxmlElement("w:color"), OxmlElement("w:u")
    color.set(qn("w:val"), "0563C1")
    underline.set(qn("w:val"), "single")
    properties.extend([color, underline])
    node = OxmlElement("w:t")
    node.text = text
    run.extend([properties, node])
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def insert_after(cursor: Paragraph, text: str = "", style: str | None = None) -> Paragraph:
    element = OxmlElement("w:p")
    cursor._p.addnext(element)
    paragraph = Paragraph(element, cursor._parent)
    if style:
        try:
            paragraph.style = style
        except KeyError:
            pass
    if text:
        paragraph.add_run(text)
    return paragraph


def find_heading(document, needle: str) -> Paragraph | None:
    target = needle.casefold()
    return next((p for p in document.paragraphs if target in p.text.strip().casefold()), None)


def replace_placeholders(document, replacements: dict[str, str]) -> None:
    paragraphs = list(document.paragraphs)
    for section in document.sections:
        paragraphs.extend(section.header.paragraphs)
        paragraphs.extend(section.footer.paragraphs)
    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                paragraphs.extend(cell.paragraphs)
    for paragraph in paragraphs:
        updated = paragraph.text
        for old, new in replacements.items():
            updated = updated.replace(old, new)
        if updated != paragraph.text:
            if paragraph.runs:
                paragraph.runs[0].text = updated
                for run in paragraph.runs[1:]:
                    run.text = ""
            else:
                paragraph.add_run(updated)


def append_section(document, heading: str, texts: list[str]) -> None:
    cursor = find_heading(document, heading)
    if cursor:
        for text in texts:
            cursor = insert_after(cursor, text)


def append_table(document, heading: str, rows: list[tuple[str, str]]) -> None:
    anchor = find_heading(document, heading)
    if not anchor:
        return
    table = document.add_table(rows=1, cols=2)
    table.style = "Table Grid"
    table.rows[0].cells[0].text, table.rows[0].cells[1].text = "Item", "Assessment"
    for left, right in rows:
        cells = table.add_row().cells
        cells[0].text, cells[1].text = left, right
    anchor._p.addnext(table._tbl)


def scanner_intro(scanner: Scanner, findings: list[Finding], application: str) -> str:
    dates = [f.last_seen or f.first_seen for f in findings if f.last_seen or f.first_seen]
    date = max(dates).strftime("%m/%d/%Y") if dates else "Unknown"
    assets = {f.asset for f in findings if f.asset}
    target = next(iter(assets)) if len(assets) == 1 else f"{len(assets)} assets/sites/repositories"
    return (
        f"The {scanner.value} tool—used for {SCANNER_PURPOSES[scanner]}—identified "
        f"{len(findings)} {plural('vulnerability', len(findings))} for {application} "
        f"in {target} (scan results through {date})."
    )


def add_scanner_summaries(document, findings: list[Finding], application: str) -> None:
    cursor = find_heading(document, "Security Tool Vulnerability Summaries")
    if cursor is None:
        raise SIAError("Template is missing the 'Security Tool Vulnerability Summaries' heading.")
    all_groups = group_findings(findings)
    for scanner in Scanner:
        scanner_findings = [finding for finding in findings if finding.scanner is scanner]
        if not scanner_findings:
            continue
        cursor = insert_after(cursor)
        run = cursor.add_run(SCANNER_HEADINGS[scanner])
        run.bold = run.underline = True
        cursor = insert_after(cursor, scanner_intro(scanner, scanner_findings, application))
        cursor = insert_after(cursor, "For detailed information, see the ")
        add_hyperlink(cursor, f"{scanner.value} vulnerability dashboard", DASHBOARDS[scanner])
        cursor.add_run(".")
        groups = [group for group in all_groups if group.scanner is scanner]
        by_asset: dict[str, list[FindingGroup]] = defaultdict(list)
        for group in groups:
            by_asset[group.asset].append(group)
        for asset, asset_groups in by_asset.items():
            cursor = insert_after(cursor, asset, "Heading 2")
            by_timeframe: dict[Timeframe, list[FindingGroup]] = defaultdict(list)
            for group in asset_groups:
                by_timeframe[group.timeframe].append(group)
            for timeframe in sorted(by_timeframe, key=lambda value: TIMEFRAME_ORDER[value]):
                tf_groups = by_timeframe[timeframe]
                cursor = insert_after(cursor, f"{timeframe.value} | {sum(g.count for g in tf_groups)} Findings", "Heading 3")
                by_resp: dict[str, list[FindingGroup]] = defaultdict(list)
                for group in tf_groups:
                    by_resp[group.responsibility].append(group)
                for responsibility in sorted(by_resp, key=str.casefold):
                    resp_groups = by_resp[responsibility]
                    cursor = insert_after(cursor, f"Responsibility of {responsibility} | {sum(g.count for g in resp_groups)} Findings", "SIA Finding 1")
                    by_severity: dict[str, list[FindingGroup]] = defaultdict(list)
                    for group in resp_groups:
                        by_severity[group.severity].append(group)
                    for severity in sorted(by_severity, key=lambda value: SEVERITY_ORDER.get(value, 99)):
                        sev_groups = by_severity[severity]
                        cursor = insert_after(cursor, f"{severity} Severity | {sum(g.count for g in sev_groups)} Findings", "SIA Finding 2")
                        for group in sev_groups:
                            date = group.first_seen.strftime("%m/%d/%Y") if group.first_seen else "Unknown"
                            kind = " Security Hotspot" if group.finding_type == "Security Hotspot" else ""
                            cursor = insert_after(cursor, f"{group.count} {plural('Instance', group.count)}{kind} of {group.name} — Present since {date}", "SIA Finding 3")


def generate_document(template: Path, output: Path, context: CRContext, findings: list[Finding]) -> Path:
    if not template.exists():
        raise SIAError(f"Official SIA template not found: {template}")
    try:
        document = Document(template)
    except Exception as exc:
        raise SIAError(f"Could not open template {template}: {exc}") from exc
    for name, base in (("SIA Finding 1", "List Bullet"), ("SIA Finding 2", "List Bullet 2"), ("SIA Finding 3", "List Bullet 3")):
        if name not in document.styles:
            style = document.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            if base in document.styles:
                style.base_style = document.styles[base]
    replace_placeholders(document, {
        "{{APPLICATION}}": context.application, "{{CR_IDENTIFIER}}": context.cr_identifier,
        "{{CHANGE_SUMMARY}}": context.change_summary, "{{ISD_RECOMMENDATION}}": context.recommendation,
        "{{ANALYST_NAME}}": context.analyst_name,
    })
    append_section(document, "ISD Analysis", [analysis_text(context, findings)])
    append_section(document, "ISD Security Observations", observation_text(context, findings))
    add_scanner_summaries(document, findings, context.application)
    append_section(document, "Detailed ISD Recommendation", recommendation_text(context, findings))
    scanners = sorted({finding.scanner.value for finding in findings}, key=str.casefold)
    risk_rows = [
        ("Components scanned", f"Yes — scanner data loaded from {joined(scanners)}" if scanners else "No scanner data loaded"),
        ("Findings outside remediation timeframe", "Yes" if any(f.timeframe is Timeframe.OUTSIDE for f in findings) else "No"),
        ("Privacy impact", "Analyst response required" if context.privacy_impact is None else ("Yes" if context.privacy_impact else "No")),
        ("Records-management impact", "Analyst response required" if context.records_impact is None else ("Yes" if context.records_impact else "No")),
    ]
    append_table(document, "Risk Management Summary", risk_rows)
    append_table(document, "Impacted NIST SP 800-53 Controls", [(item, "Applicable") for item in impacted_controls(context, findings)])
    output.parent.mkdir(parents=True, exist_ok=True)
    document.save(output)
    return output.resolve()


# Questions and the main run sequence


def ask_bool(question: str, current: bool | None) -> bool | None:
    if current is not None or not sys.stdin.isatty():
        return current
    while True:
        answer = input(f"{question} [y/n/unknown]: ").strip().casefold()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        if answer in {"", "u", "unknown"}:
            return None
        print("Enter y, n, or unknown.")


def choose_application(options: list[str], aliases: ApplicationAliases) -> str:
    if not options:
        raise SIAError("No application names could be derived from the exports.")
    if len(options) == 1:
        show_success(f"Application found in app_aliases.yaml: {options[0]}")
        return options[0]
    if not sys.stdin.isatty():
        raise SIAError("Pass --application with one of: " + ", ".join(options))
    print("Applications found in the selected scans:")
    for value in options:
        print(f"  - {value}")
    print("Type an application name or any alias from app_aliases.yaml.")
    while True:
        answer = input("Application name or acronym: ").strip()
        preferred_name = aliases.resolve(answer)
        if preferred_name in options:
            show_success(f"Using {preferred_name}")
            return preferred_name
        if preferred_name:
            print(f"{preferred_name} is in app_aliases.yaml, but it was not found in these scans.")
        else:
            print(f"{answer!r} was not found in app_aliases.yaml.")


def argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate an SIA from local scanner CSV exports.")
    parser.add_argument("--files", nargs="*", type=Path, help="CSV exports; scanner type is detected by schema")
    parser.add_argument("--manual", action="store_true", help="Use the native multi-file picker")
    parser.add_argument("--browse-folder", action="store_true", help="Browse to a folder and import its newest exports")
    parser.add_argument("--data-dir", action="append", type=Path, help="Discover and import exports from this folder; repeatable")
    parser.add_argument("--no-import", action="store_true", help="Read selected exports in place instead of copying them")
    parser.add_argument("--application")
    parser.add_argument("--all", action="store_true", help="Portfolio mode: include all applications")
    parser.add_argument("--aliases", type=Path, default=aliases_file)
    parser.add_argument("--template", type=Path, default=template_file)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cr-id", default="")
    parser.add_argument("--analyst-name", default=your_name)
    parser.add_argument("--change-summary", default="")
    parser.add_argument("--recommendation", choices=("Approve", "Defer", "Unknown"), default="Unknown")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--as-of", help="Policy evaluation date: YYYY-MM-DD")
    boolean = argparse.BooleanOptionalAction
    parser.add_argument("--firewall", action=boolean, default=None)
    parser.add_argument("--server-build", action=boolean, default=None)
    parser.add_argument("--decommission", action=boolean, default=None)
    parser.add_argument("--encryption-auth", action=boolean, default=None)
    parser.add_argument("--privacy-impact", action=boolean, default=None)
    parser.add_argument("--records-impact", action=boolean, default=None)
    return parser


def run(argv: list[str] | None = None) -> Path | None:
    args = argument_parser().parse_args(argv)
    create_workspace()
    show_heading("Security Impact Analysis Automation")
    show_info(f"Working folder: {sia_folder}")

    if args.manual:
        paths = choose_csvs_with_dialog()
    elif args.browse_folder:
        selected_folder = choose_folder_with_dialog()
        paths, rejected = discover_csvs([selected_folder] if selected_folder else [])
        if rejected:
            show_warning(f"Ignored {len(rejected)} unsupported CSV file(s).")
    elif args.files:
        paths = [path.resolve() for path in args.files]
    elif args.data_dir:
        paths, rejected = discover_csvs(args.data_dir)
        if rejected:
            show_warning(f"Ignored {len(rejected)} unsupported CSV file(s).")
    else:
        # Normal repeat runs use the managed scanner folders beside this script.
        paths, rejected = discover_csvs([scan_data_folder])
        if rejected:
            show_warning(f"Ignored {len(rejected)} unsupported CSV file(s).")
        if not paths and sys.stdin.isatty():
            print("No stored exports were found. Choose a folder containing your downloads.")
            selected_folder = choose_folder_with_dialog()
            paths, rejected = discover_csvs([selected_folder] if selected_folder else [])
    if not paths:
        raise SIAError("No valid scanner CSVs found. Use --manual, --browse-folder, --files, or --data-dir.")
    if not args.no_import:
        paths = import_exports(paths)

    show_heading("Selected scanner exports")
    findings, skipped, seen = [], [], set()
    for path in paths:
        scanner, parsed, rejected_rows = parse_csv(path)
        if scanner in seen:
            raise SIAError(f"More than one {scanner.value} export selected; select one per scanner.")
        seen.add(scanner)
        show_info(f"{scanner.value}: {path.name}")
        findings.extend(parsed)
        skipped.extend(f"{path.name} {reason}" for reason in rejected_rows)
    if skipped:
        show_warning(f"Skipped {len(skipped)} record(s):")
        for reason in skipped:
            print(f"  - {reason}", file=sys.stderr)
    aliases = ApplicationAliases(args.aliases.resolve())

    # Store the preferred YAML name on every recognized finding. Unknown names
    # stay visible in the warning instead of quietly becoming new applications.
    recognized_findings = []
    unknown_app_counts: Counter[str] = Counter()
    for finding in findings:
        preferred_name = aliases.resolve(finding.application)
        if preferred_name:
            recognized_findings.append(replace(finding, application=preferred_name))
        else:
            unknown_app_counts[finding.application or "(blank)"] += 1
    if unknown_app_counts:
        details = ", ".join(
            f"{name} ({count})"
            for name, count in sorted(unknown_app_counts.items(), key=lambda item: item[0].casefold())
        )
        show_warning(f"Application names not found in app_aliases.yaml: {details}")

    options = sorted({finding.application for finding in recognized_findings}, key=str.casefold)
    if args.all:
        application = "all"
        # Portfolio mode keeps unknown records visible so they are not lost.
        selected = [
            replace(finding, application=aliases.resolve(finding.application) or finding.application)
            for finding in findings
        ]
    else:
        requested_application = args.application or choose_application(options, aliases)
        application = aliases.resolve(requested_application)
        if application is None:
            raise SIAError(
                f"{requested_application!r} is not a preferred name or alias in app_aliases.yaml."
            )
        selected = [finding for finding in recognized_findings if finding.application == application]
    if not selected:
        raise SIAError(f"No findings matched {application!r}. Available: {', '.join(options)}")
    as_of = datetime.fromisoformat(args.as_of).replace(tzinfo=timezone.utc) if args.as_of else None
    selected = apply_policy(selected, as_of)
    if args.dry_run:
        show_heading("Interpretation preview")
        print(dry_run_preview(selected))
        return None
    context = CRContext(
        application=application,
        cr_identifier=args.cr_id,
        change_summary=args.change_summary,
        recommendation=args.recommendation,
        firewall_change=ask_bool("Does the CR add or change firewall rules, ports, or services?", args.firewall),
        server_build=ask_bool("Does the CR build or rebuild a server?", args.server_build),
        decommissioning=ask_bool("Does the CR decommission a component?", args.decommission),
        encryption_or_authentication=ask_bool("Does the CR change encryption or authentication?", args.encryption_auth),
        privacy_impact=ask_bool("Does the CR have a privacy impact?", args.privacy_impact),
        records_impact=ask_bool("Does the CR have a records-management impact?", args.records_impact),
        analyst_name=args.analyst_name,
    )
    output = args.output or finished_sia_folder / f"SIA_{slug(args.cr_id or application)}_{datetime.now().date().isoformat()}.docx"
    result = generate_document(args.template.resolve(), output.resolve(), context, selected)
    show_success(f"Finished SIA written to {result}")
    if os.name == "nt":
        try:
            os.startfile(result)  # type: ignore[attr-defined]
        except OSError:
            pass
    return result


def main() -> None:
    try:
        run()
    except (SIAError, ValueError) as exc:
        print(f"{color('ERROR', '1;31')}: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
