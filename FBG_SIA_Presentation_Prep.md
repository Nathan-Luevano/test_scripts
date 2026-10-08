# FBG Security Impact Analysis: Joe Review Preparation

**Change request:** CR202609281316  
**Application:** Food Buying Guide (FBG) Web Tool  
**Release:** 1.52.0  
**Recommendation in finalized SIA:** Conditionally Approve  
**Original planned deployment:** October 8, 2026  
**Meeting format:** 30 minutes across four SIAs; aim for **5 minutes on FBG**, with approximately 1-2 minutes for questions  
**Evidence reviewed:** Finalized four-page FBG SIA screenshots, Austin Lear's October 7 email, project release/change descriptions, Tenable/Invicti and SonarQube screenshots  
**Prepared:** October 8, 2026

> **Purpose:** This is a speaking guide plus technical Q&A. It is not a substitute for the formal SIA. Attribute statements to their source, distinguish identified findings from verified remediation, and do not characterize unverified changes as closed.

## 1. Five-minute presentation script

### 0:00-0:50: Application and change overview

"For FBG, CR202609281316 is a maintenance release for the Food Buying Guide Web Tool, version 1.52.0. The web tool supports food-buying and meal-contribution information. This isn't a hosting migration. The release includes user-interface and administrative improvements, wording and URL updates, corrections to generated PDFs and user guides, and one targeted security remediation: an ASP.NET stack trace disclosure in the AltText pages.

The planned deployment date in the SIA is October 8."

### 0:50-1:35: Security impact and reason

"ISD identified a **positive security impact** because release 1.52.0 explicitly includes remediation of the low-severity stack trace disclosure. A stack trace is internal diagnostic output that can reveal application code paths and technical details to someone accessing the web app.

The deployment notes discuss ASP.NET CustomErrors, which is intended to prevent detailed error output from being exposed to external visitors. That positive impact does not mean the application has no other vulnerabilities or that the fix is already independently validated."

### 1:35-3:30: Security scan findings

"For Nessus, we identified **18 findings: 1 Critical, 9 High, and 8 Medium**. **Nine are outside** the permitted remediation timeframe and nine are within.

The overdue Critical finding is a September Windows Server 2022 security update, flagged as KEV in the SIA. The other overdue findings include a July SQL Server update, an SSL certificate hostname mismatch, and six Intel Branch History Injection configuration findings. The Intel findings have a documented waiver through October 12.

We contacted Austin for an update. He said he did not recall seeing the Nessus findings, so ISD provided the CSV export. The team's remediation statuses and dates were still pending confirmation at the time of this SIA.

For Invicti, there are **two open findings: one Medium and one Low**. The Low is the ASP.NET stack trace disclosure targeted by this release. Austin said it has been addressed and should clear on the next scan, so we're awaiting scan validation. The Medium is an SSL certificate reported as about to expire; its current certificate status requires verification.

For SonarQube, the SIA reports **zero identified security vulnerabilities** across the FBG codebases in the October 5 review. That is a scan result, not a guarantee of zero risk. The screenshots also show code-quality findings and zero reported test coverage, which need to be interpreted separately."

### 3:30-4:40: Recommendation and conditions

"ISD recommends **conditional approval**, rather than unconditional approval, because there is a security improvement in scope but the other scan findings remain outstanding.

The conditions require the application team to provide ISD with updated Nessus remediation statuses and planned dates, prioritize overdue findings according to risk and severity, and remediate within the USDA DR 3530-006 timeframes specified in the SIA: 14 days for Critical and 30 days for High, Medium and Low. The stack trace fix should also be verified in the next Invicti scan."

### 4:40-5:00: Close

"The main takeaway is that this is a routine maintenance release with one positive security fix, but there is still outstanding platform and application security debt. The Critical KEV-flagged Windows finding and the near-term Intel waiver expiration are particularly important for follow-up."

---

## 2. Exact finalized SIA walkthrough, page by page

### Page 1: CR information and change description

- **CR:** 202609281316.
- **Change type:** Release.
- **Release:** FBG Web Tool 1.52.0.
- **Planned deployment:** October 8, 2026.
- **System categorization:** Moderate.
- **SIA recommendation:** Conditionally Approve.
- **Scope:** Existing web application maintenance, defect correction, content/label updates, and one web application security remediation. No major hosting move or operating-system patch rollout is described as part of this release.

**Change items to explain if asked:**

| Change | In plain terms | Why it matters |
|---|---|---|
| Admin edits Serving Size Description | Admins can modify descriptions in the Serving Size per Meal Contribution dropdown | Improves administrative control of the food data presented to users; access authorization should remain appropriate. |
| Rename AP and EP column headings | Updates English display labels in the web app | Primarily presentation and consistency. Do not claim a new security control. |
| Fix ASP.NET Stack Trace Disclosure on AltText pages | Prevents internal error diagnostics from being disclosed through those pages | **Positive security impact**: reduces unintended technical information disclosure. |
| Replace fns.usda.gov references with fna.usda.gov | Updates links and references, with link validation in scope | Incorrect changes could break references or lead users to unwanted destinations; not evidence of a wholesale host migration. |
| Update automated email FNS naming to FNA | Aligns outgoing email content with agency naming | Primarily communications/content consistency. |
| Fix RAW PDF page-count offset | Corrects the first-page total page count by one | Output accuracy; not a direct security fix. |
| Rename administrative and user-guide PDFs | Updates downloadable guide filenames | Documentation consistency and link integrity. |
| Update User Guide 1.52.0 | Keeps documentation in sync with release changes | Operational usability. |

**Key distinction from DG:** DG was a hosting and DNS migration with an availability incident; FBG is a maintenance release with a specific information-disclosure remediation.

### Page 1: JIRA/security-specific reference

- **FBG-188:** Netsparker/Invicti Low, Stack Trace Disclosure (ASP.NET), AltText pages.
- **FBG-200:** RAW PDF first-page total page-count correction (not a security finding).

**How to explain a stack trace:** When application code encounters an unhandled exception, the generated error page can disclose internal call stacks, class names, methods, and sometimes file paths. These are reconnaissance details that can help an attacker understand application internals. The screenshot shows ASP.NET methods in the response body, demonstrating why this is classified as information disclosure, not evidence of remote code execution.

### Page 2: ISD Analysis and Security Observations

The finalized SIA identifies a **positive security impact** because of the planned remediation of the Low-severity ASP.NET stack trace disclosure. It also lists remaining Nessus and Invicti findings.

The deployment documentation discusses configuring ASP.NET `CustomErrors` to suppress detailed application error responses and indicates that the production environment is expected to have protective configuration enabled; UAT may differ.

**Important technical nuance:**
- `customErrors mode="Off"`: detailed exceptions can be shown to external users.
- `customErrors mode="RemoteOnly"`: detailed errors can be shown locally while remote users see a generic response.
- `customErrors mode="On"`: error information is suppressed for local and remote visitors, subject to how the application routes errors.
- Error handling should still preserve useful restricted internal logging.
- Configuration expectations are not proof of actual production effectiveness. The correct closure evidence is a deployment/configuration check plus a successful retest.

**Official reference:** https://learn.microsoft.com/en-us/aspnet/web-forms/overview/older-versions-getting-started/deploying-web-site-projects/displaying-a-custom-error-page-cs

### Page 2-3: Tenable Nessus, infrastructure/network scanning

**Total:** 18 findings: **1 Critical, 9 High, 8 Medium**.

**Outside permitted remediation timeframes: nine findings; Platform Owner**

| Severity/count | Name as reported in SIA | Why it matters | Status to describe |
|---|---|---|---|
| 1 Critical | KB5122882: Windows Server 2022 / Azure Stack HCI 22H2 Security Update (September 2026) | Missing security update; SIA flags associated finding as CISA KEV and lists a missed September 22 due date. | **Unresolved pending owner status. Escalation priority.** Verify the specific underlying CVE linked to the KEV designation; a KB can address multiple CVEs. |
| 1 High | Security Updates for Microsoft SQL Server (July 2026) | Database-engine security patching remains outstanding. | Unresolved, remediation date requested. |
| 1 Medium | SSL Certificate with Wrong Hostname | Certificate identity does not match the hostname being accessed. Can cause validation failures or undermine secure client connection if clients ignore errors. | Unresolved; confirm affected endpoint and correct certificate binding. |
| 6 Medium | Windows Speculative Execution Configuration Check: Intel BHI (CVE-2022-0001) | Potential processor-side-channel exposure when mitigations are not correctly applied. | Documented DISC waiver through **October 12, 2026**; waiver does not equal remediation. Confirm renewal, mitigation, or closure before expiry. |

**Within permitted remediation timeframes: nine findings**

- **Application Team: 4 High**  
  - Microsoft .NET Framework security updates, September 2026: **1**.  
  - Microsoft SQL Server security updates, September 2026: **3**.
- **Platform Owner: 4 High and 1 Medium**  
  - **Command Path Injection: 3 High**. This Tenable finding relates to insecure PATH ordering where lower-privilege users could plant a malicious executable that is run in a more privileged context. **Do not confuse it with a demonstrated internet-facing web application's OS command injection.**  
  - Microsoft Windows Update Reboot Required: **1 High**. Updates may be staged but not fully applied until the system restarts.  
  - SSL Certificate with Wrong Hostname: **1 Medium**. An additional occurrence is listed within timeframe; do not assume it is the identical affected host as the overdue occurrence.

**Official technical reference for Command Path Injection:** https://www.tenable.com/plugins/nessus/345664  
**Official Intel BHI (CVE-2022-0001) reference:** https://www.intel.com/content/www/us/en/developer/articles/technical/software-security-guidance/technical-documentation/branch-history-injection.html

**Application-team communication:**

On October 7, Austin Lear replied that he **did not recall seeing the Nessus findings** and asked for a portal or file listing them. ISD subsequently provided a CSV export. The finalized SIA records that remediation status and planned corrective action are **pending**. Do not say Austin acknowledged remediation ownership, began patching, or provided a timeline.

**Joe's likely question: "Why approve with a Critical overdue KEV?"**  
"ISD is not treating it as remediated. We identified the Critical finding and explicitly require current remediation status and planned dates. Because it is designated KEV in the SIA, it needs priority escalation under the applicable agency process. Conditional approval is a recommendation, not formal risk acceptance; if the designated risk authority cannot accept the unresolved risk, approval may have to be delayed."

**Nuance about KEV:** The SIA associates the September Windows update finding with KEV. To make a defensible exploit claim, identify the **exact CVE** behind the affected Nessus plugin and verify it in CISA's catalog. The KB number alone is not sufficient to identify the exploited flaw. CISA catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog

### Page 3: Invicti, dynamic application security testing (DAST)

**Finalized SIA total:** **2 open findings: 1 Medium and 1 Low**.

| Finding | Severity | Environment/status | Presentation explanation |
|---|---|---|---|
| Stack Trace Disclosure (ASP.NET) | Low | First seen June 11, 2026; outside remediation window. The release explicitly addresses it. Austin says addressed, next scan pending. | "Detailed ASP.NET errors could disclose implementation details. The fix is reported complete, but a subsequent scan must confirm it." |
| SSL Certificate Is About to Expire | Medium | First seen September 11, 2026; within window as classified by the SIA at time of its report. A technical screenshot gives expiry **September 30, 2026**. | "The scanner warned the certificate would expire; as of October 8 the listed date has passed. Ask whether it has been renewed and confirm the certificate on the actual endpoint. Don't assume it remains expired or was renewed." |

**Crucial distinction:**
- **Wrong Hostname (Nessus)**: certificate subject/SAN does not match hostname.
- **About to Expire (Invicti)**: certificate validity date is approaching, or has passed since the scan.
- They can occur on different endpoints and require different fixes.

**Austin's actual message (October 7):** "We addressed the Invicti finding and it should clear during the next scan." In context, this most likely refers to the Stack Trace Disclosure remediation explicitly in scope. The email does **not** establish that every Invicti issue is fixed, or that a retest already passed.

**Potential discrepancy:** The Invicti screenshot still shows Stack Trace Disclosure as **Present**, but this is not necessarily contradictory if the scan predates Austin's reported fix. Verify scan date and run a follow-up test.

**Other visible issues in an Invicti technical report:**
- Possible BREACH Attack Detected (Medium).
- Internal Server Error.
- Misconfigured Access-Control-Allow-Origin (CORS) Header.
- Possible security-header weaknesses and informational findings.

Some of these screenshots show **Accepted Risk** dispositions, while the SIA counts **two open findings**. Do **not** inflate the open count by adding every item in a scan-report navigation pane without reconciling status and scope. Conversely, an "Accepted Risk" status in a scanner does not establish that a formal USDA risk waiver was approved.

**BREACH, briefly:** Exploitation can infer secret values via changes in compressed HTTPS response length when sensitive and attacker-controlled data occur together. "Possible" is not proof that sensitive data was extracted.

**CORS, briefly:** Overly broad or incorrect `Access-Control-Allow-Origin` rules can allow unintended websites to read responses in a browser under some conditions; true risk depends on the allowed origin and credential handling.

**Internal Server Error:** HTTP 500 means the application encountered a server-side error. It is not automatically exploitable; exposure of debugging details is the more direct information-disclosure concern.

### Page 3: SonarQube, static analysis (SAST)

The SIA reports **zero security vulnerabilities in the FBG codebases** as of October 5, 2026. The two supplied SonarQube dashboard screenshots show:
- Both projects: **Quality Gate Passed**, **0 open vulnerabilities**, **0 security hotspots**, **0 accepted issues**.
- First dashboard: **53 bugs**, **947 code smells**, **0.0% coverage**, **19.3% duplication**.
- Second dashboard: **66 bugs**, roughly **2.1k code smells**, **0.0% coverage**, **27.4% duplication**, plus a warning that the last analysis had warnings.

**What to say:** "SonarQube didn't identify open security vulnerabilities in the reported FBG codebases. There are separate reliability/maintainability findings and zero reported coverage, so I am not equating a passed gate with a clean bill of security health."

**Important qualifications:**
- "Bugs" are code reliability issues; they are not automatically vulnerabilities.
- "Code smells" are maintainability indicators, not automatically security findings.
- "Coverage 0%" could mean coverage reports were never configured/imported, not necessarily that developers wrote zero tests.
- A Quality Gate Pass depends on its specific conditions and can focus on **new code**, even while overall-code issues remain.
- A passing gate also does not undo the separate Invicti and Nessus findings.
- Screenshot project titles are not visible; the SIA is the evidence for attributing these summarized results to FBG. If challenged, open the project names and analysis date in SonarQube.

**Official Sonar references:**  
https://docs.sonarsource.com/sonarqube-server/2026.1/quality-standards-administration/managing-quality-gates/introduction-to-quality-gates  
https://docs.sonarsource.com/sonarqube-cloud/getting-started/first-analysis

### Page 3: Detailed ISD Recommendation with Conditions

The finalized SIA's recommendation is **Conditionally Approve**. Its conditions are:

1. **Nessus status and dates:** The application team must provide ISD with updated remediation statuses and planned remediation dates for outstanding Nessus findings.
2. **Prioritize overdue vulnerabilities:** Overdue findings should be handled according to risk and severity.
3. **Meet USDA DR 3530-006 requirements:** Remediate within applicable agency-approved timeframes and processes.
4. **Specified remediation targets:** The SIA says Critical within **14 days** and High, Medium, and Low within **30 days**.

**How to present the overlap:** Conditions 2-4 collectively enforce vulnerability management and timely remediation; you do not need to read every similar line separately.

**If Joe asks why no separate stack trace retest condition appears:** The release scope explicitly remediates the stack trace and Austin reported it addressed. Nevertheless, closure still depends on a subsequent Invicti scan. That scan-validation requirement should be tracked even though the finalized formal conditions are focused on Nessus and generic remediation deadlines.

**If Joe asks why no special SSL-expiry condition appears:** The generic vulnerability-management obligations still apply, but the September 30 expiration date is a specific status item worth verifying urgently. An updated SIA could call it out explicitly if a current certificate check shows an ongoing problem.

### Page 4: Standard agency requirements

The SIA also lists:
- Notify the Project Manager and designated FNA leadership about production outages.
- FNA DevOps Platform Security Compliance Requirements.
- USDA DR 3545-003: suitability requirements for personnel access.
- USDA DR 3580-004: securing remote access to USDA systems and client devices.

These are standing organizational requirements, separate from the CR-specific risk conditions. Do not spend much of the five-minute presentation reading leadership names and regulation titles unless Joe asks.

### Page 4: Risk Management Summary

| Question in SIA | Answer | Explanation |
|---|---|---|
| Lead aware of security concerns? | Yes | The team was contacted about findings and confirmed the planned Invicti fix; for Nessus, the team requested the CSV because it had not previously seen the results. **Do not imply full awareness of every Nessus finding before ISD shared them.** |
| Software/components scanned? | Yes | Nessus, Invicti and SonarQube results were reviewed. |
| Known vulnerabilities? | Yes | 18 Nessus findings and 2 open Invicti findings in the SIA. |
| Privacy/PII concerns? | No | No additional PII impact identified within the scoped maintenance changes; not a guarantee that FBG holds no PII. |
| Records management concerns? | No | No material records-management issue identified from the release description. |

### Page 4: Impacted NIST SP 800-53 controls

- **RA-5 (Vulnerability Monitoring and Scanning)** is the control actually listed in the finalized FBG SIA. Its role is to identify, track, prioritize, and validate remediation of known vulnerabilities.
- Related concepts **if Joe asks**, but do not claim they were listed: **SI-2** (Flaw Remediation), **SI-11** (Error Handling), **CM-2** (Baseline Configuration), **SC-8** (Transmission Confidentiality and Integrity).
- Stack trace suppression aligns directly with proper error handling and avoiding unintended information exposure, even though the finalized table only explicitly identifies RA-5.

---

## 3. Evidence timeline

| Date | Evidence | What it establishes |
|---|---|---|
| June 11, 2026 | Invicti first recorded ASP.NET stack trace disclosure | Longstanding Low-severity finding, past the remediation window in the SIA. |
| September 11, 2026 | Invicti first identified SSL Certificate Is About to Expire | Certificate health finding; the screenshot records expiry on September 30. |
| September 22, 2026 | Listed overdue due date for Critical Windows finding | SIA marks it KEV and overdue. Underlying CVE should be checked. |
| September 30, 2026 | Expiration date recorded by older Invicti screenshot | Verify live certificate status rather than assume the old certificate is still active. |
| October 1, 2026 | Nessus scan date reported in finalized SIA | Basis for the 18 Nessus findings. |
| October 5, 2026 | SonarQube review date in SIA | Basis for the 0 identified security vulnerability summary. |
| October 7, 2026 | Austin Lear's email | He does not recall previously receiving Nessus findings; he reports the Invicti fix addressed and expected to clear next scan. |
| October 2026 SIA review | ISD sends Austin CSV export | Remediation status and dates remain pending. |
| October 8, 2026 | Planned FBG 1.52.0 deployment | Planned date in SIA; verify actual deployment before asserting it happened. |
| October 12, 2026 | Intel BHI waiver expiry in SIA | Verify closure, extension, or appropriate handling before it lapses. |

---

## 4. Questions Joe is likely to ask

### About the assessment itself

**Why does ISD say the change has a positive security impact?**  
"Because remediation of an identified ASP.NET stack trace disclosure is explicitly included in release 1.52.0. The positive finding applies to that security improvement, not the entire application's unresolved vulnerability posture."

**Why is the recommendation conditional instead of unconditional?**  
"Because there are outstanding Nessus and Invicti issues, including an overdue Critical Windows update flagged KEV. The application team still owes us remediation status and dates; conditional approval doesn't waive those requirements."

**Did the application team actually fix the stack trace?**  
"Austin said it was addressed. We have not verified that through a clean follow-up Invicti scan, so I distinguish the application's reported fix from independent validation."

**What happened with the Nessus outreach?**  
"During the SIA review, Austin said he hadn't seen those findings and asked for the list. ISD sent the Nessus CSV. Their remediation status and dates were still pending when the SIA was prepared."  
*If Joe asks the exact date: October 7, 2026. Do not imply earlier outreach.*

**Are all 18 vulnerabilities owned by FBG developers?**  
"No. The SIA divides findings into Platform Owner and Application Team responsibilities. The application team needs to coordinate with ISD and platform owners rather than personally patch assets it doesn't administer."

**Why is the Critical Windows update a concern?**  
"It's an overdue Critical system finding and the SIA flags it as associated with a Known Exploited Vulnerability. I would identify the exact CVE from the plugin and escalate under the applicable federal/agency process."

**What does CISA KEV mean?**  
"It is a catalog of vulnerabilities supported by evidence of real-world exploitation, not merely vulnerabilities that could theoretically be exploited."

**What happens when the BHI waiver expires October 12?**  
"We need the waiver owner to show that the findings have been remediated, that a properly approved extension is in place, or that they have been otherwise handled through the authorized risk process. The waiver does not itself fix the issue."

**Why are there two SSL certificate findings from two tools?**  
"They are different classes of findings: Nessus has hostname mismatches, while Invicti has a near-expiry finding. We need to identify affected endpoints and verify current state separately."

**Why do the Invicti report screenshots list more than two issues?**  
"The technical report shows additional findings with different dispositions, including scanner-level Accepted Risk. The SIA's current open vulnerability summary counts two. We shouldn't add accepted or informational items without reconciling scope and status; scanner acceptance isn't proof of an official agency waiver."

**Why does SonarQube say Passed while showing bugs and 0% coverage?**  
"The quality gate evaluates its configured conditions, which may emphasize new code. Zero reported coverage can also reflect missing imported coverage data. A passed gate does not mean the code has no bugs or no security exposure."

**If the release only fixes a Low finding, is it worth approving despite a Critical overdue finding?**  
"The release provides a concrete security improvement, but approval is a risk governance decision. ISD must disclose overdue Critical risk, its KEV status, and the lack of confirmed remediation. The appropriate authority may require escalation or defer approval."

### About the technology

**What is ASP.NET?**  
"Microsoft's web-application framework/runtime used to serve the FBG pages. Its exception and error handlers can control what the website returns if a request fails."

**What is a stack trace?**  
"A sequence of calls leading to an error. Useful to developers, but it can reveal internal methods, software structure and paths to attackers if included in public error responses."

**Is stack trace disclosure the same as SQL injection or remote code execution?**  
"No. By itself it's an information leak. It may help reconnaissance but does not prove an attacker can inject SQL or run commands."

**What does `CustomErrors` do?**  
"It controls whether ASP.NET shows detailed exception information or generic error pages. Enabling it for remote visitors can suppress leaked implementation details; retesting must confirm that the configuration actually works."

**What are AP and EP?**  
"In Food Buying Guide terminology, As Purchased and Edible Portion. These column headings help distinguish food quantities before and after trimming, preparation or unusable portions."

**What's a CVE versus a KB?**  
"A CVE identifies a vulnerability. A KB identifies a Microsoft update or support article and can cover multiple CVEs. To assess KEV correctly, match the scanner plugin to the precise CVE."

**What is Intel BHI, CVE-2022-0001?**  
"A speculative-execution side channel where branch prediction history may be manipulated to infer privileged data under certain conditions. It's mainly a host/processor and mitigation-configuration issue, not a direct vulnerability in FBG's serving-size feature."

**What is PATH-based command injection?**  
"If a privileged process resolves an executable through an unsafe environment PATH, a lower-privilege user may be able to place a malicious executable earlier in that search path. The FBG Nessus plugin concerns the host's PATH configuration; don't call it a proven remote web command injection flaw."

**What does Reboot Required mean in Nessus?**  
"Certain Windows updates have not finished applying until the system reboots. The finding does not tell us that the reboot is safe during business hours; a coordinated maintenance window may be needed."

**What is an SSL/TLS certificate hostname mismatch?**  
"The certificate's DNS identity does not match the name clients are connecting to. It can cause browsers or scanners to reject trust in the secure connection."

**What if a certificate has actually expired?**  
"Clients can reject it and show warnings or prevent normal access. The older scan date shows expiration September 30, so I'd request a current certificate check, not assume the past scan represents today's state."

**Does a zero-vulnerability SonarQube report mean all tests passed?**  
"No. Static-analysis results and test coverage are different. Zero reported vulnerabilities only means that project analysis did not identify open issues classified as vulnerabilities within the analyzed scope and rules."

**SAST versus DAST versus infrastructure scanning?**  
"SonarQube examines code statically. Invicti interacts with the running web application. Nessus assesses systems, patching and network/host configurations. Each tool has a different scope and limitations."

**What is the CIA triad?**  
"Confidentiality, Integrity and Availability. Suppressing stack traces directly supports confidentiality, while unsafe redirects, broken links or certificate expiry could impact availability and user trust."

**What are the five Zero Trust pillars?**  
"Identity, Devices, Networks, Applications and Workloads, and Data. Zero Trust emphasizes context-based evaluation and least privilege, not automatically trusting a user because they are inside a perimeter."

**What is RA-5?**  
"NIST SP 800-53 Vulnerability Monitoring and Scanning. It is about recurring identification, assessment and tracking of weaknesses, with follow-up remediation verification."

---

## 5. Points to watch closely before Joe's review

1. **Overdue Critical KEV:** The SIA labels the September Windows update as KEV but does not show the underlying CVE in the screenshots. Confirm the specific exploit-listed CVE and current remediation/escalation status.
2. **Waiver nearing expiry:** Intel BHI six occurrences have a documented DISC waiver through October 12, 2026. Confirm whether the waiver remains valid after that date.
3. **SSL expiry date already passed:** An Invicti technical screenshot lists September 30, 2026 as the certificate expiration date. As of October 8, a newer certificate may or may not have replaced it; verify.
4. **Stack trace still shown "Present" in a prior scan:** Austin says fixed; a follow-up scan is needed to prove closure.
5. **Accepted Risk is not formal risk acceptance:** Do not assume the status of the BREACH/CORS/internal-server-error issues constitutes a formally approved agency waiver.
6. **Quality Gate Passed != all security checks passed:** The dashboards show zero security vulnerabilities but other code-quality findings and zero reported test coverage.
7. **SIA condition does not substitute for risk acceptance:** If policy requires formal exception handling for an overdue KEV or unremediated Critical flaw, the approver needs that process, not just a status-update request.
8. **Do not describe FBG as a hosting migration:** This release updates domain references and application functionality but is not the DG DNS/KWAPS migration.
9. **Do not report the Nessus patch work as underway:** Austin requested the CSV; he did not provide a remediation date or say he started fixing the findings.
10. **Confirm actual deployment status:** October 8 is the planned date in the SIA; do not claim version 1.52.0 has been deployed unless it is confirmed.

---

## 6. Thirty-second fallback, if the four-SIA meeting is running behind

"FBG 1.52.0 is a maintenance release with administrative, labeling, link and document updates, plus remediation of a Low ASP.NET stack trace disclosure. ISD recommends conditional approval because the release improves error handling, but 18 Nessus findings remain, including an overdue Critical Windows update flagged KEV, and two open Invicti findings were reported. Austin confirmed the stack trace issue was addressed but still needs a clean rescan. He had not seen the Nessus list, so ISD provided the CSV and requires remediation status and dates. The conditions enforce prioritization and remediation under USDA DR 3530-006."

**One-line takeaway:** "FBG is a maintenance release with a positive, targeted stack-trace security fix, but conditional approval preserves accountability for overdue infrastructure findings and independent scan validation."
