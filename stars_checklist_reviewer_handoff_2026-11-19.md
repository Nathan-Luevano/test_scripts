# STARS Security Engineering Checklist: Finalization and Two-Week Handoff

**Prepared:** Thursday, 2026-11-19  
**Handoff purpose:** Transfer STARS checklist review ownership today, prioritize actual work for the upcoming two-week absence, and support completion of the annual update/final validation without starting unnecessary new requests.  
**Most recent reviewer guidance:** Michael's Teams feedback dated **2026-11-10**, supplied as `IMG_689739C7-DB87-45E7-96BA-898DEFB0A499.jpeg`.  
**Current deployment:** **FNA Azure VMware Solution (AVS)**. Legacy STARS SSP/checklist references to DISC may be historical or separately inherited services, not evidence STARS currently runs on DISC PaaS.  
**Primary checklist source:** [50-control screenshot-based initial-validation review](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_security_checklist_initial_validation_review_2026-10-30.md).  
**Technical access guide:** [Read-only Azure Resource Graph / AVS playbook](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_avs_read_only_resource_graph_playbook_2026-11-19.md).

> **READ THIS FIRST:** The October 30 document is an earlier **working draft** based on 14 screenshot pages. It lists 14 existing ISD notes and 36 proposed drafts. **Do not assume those 36 cells are still blank on November 19.** Review the **current STARS workbook, especially column J Initial Validation Results and the Technical Party POC Updates**, before changing anything. This November 19 document **supersedes earlier broad follow-up advice** wherever the reviewer said the annual response round is closed or where controls are owned by the AVS provider. Neither source establishes that most application-team questions went unanswered; that must be checked.

## Executive handoff status

**Work already performed / documented**
- Reviewed all **50** STARS security engineering controls from 14 pages of the then-current printed checklist.
- Created dated initial-validation draft language and a source index, **with 14 reviewer-populated items preserved** as of October 30.
- Identified migration-related inconsistencies between old DISC environment text and the current FNA AVS architecture.
- Traced major controls to the SSP, Audit and Accountability SOP, Access Control SOP, SQL/PII descriptions, audit events and enterprise inherited services.
- Flagged potential WAF, encryption, database audit, source-code scanning and applicability questions; these are **review topics, not independently confirmed security findings**.
- Received the November 10 reviewer direction to stop broad repeated questions, rely on verified inherited controls and finalize the annual checklist.

**What has not been established from the available evidence**
- Whether the application team actually responded to a majority of open items; the live POC response columns are not available to this document.
- Current AVS network/subscription visibility, all web server TLS configurations, effective Apache ModSecurity protection, complete MDE enrollment, current SQL vulnerability findings, and final ISD reviewer approvals.
- Which prior drafts have since been pasted, edited or closed. **The 27 Fully Implemented, 22 Partially Implemented, 1 Not Applicable labels in the October 30 photo are historical *reported* statuses, not current or verified final outcomes.**

## Priority legend and first-day assignment

| Priority | Definition | Instruction |
|---|---|---|
| **P0: Finalization blocker** | Reviewer needs a bounded decision, current evidence, or an explicitly documented nonresponse before the assessment is finalized | Address first; if evidence is not accessible, identify the owner and precise blocker |
| **P1: Material verification/cleanup** | Existing evidence and inherited scope can probably resolve the item | Validate internally, cross-reference known records, avoid duplicative app questions |
| **P2: Routine closure/editorial** | No specific material weakness has been demonstrated | Close using available evidence or a concise exception note, not a new questionnaire |

### Immediate tasks to transfer today

1. **Identify the authoritative live workbook and its location/version.** Confirm whether column J is the current initial/final-validation working column and identify the application-team response column. Preserve prior entries, make an approved working copy, and capture last modified date.
2. **Assign review ownership.** ISD reviewer for final dispositions; **Dom (primary) and JP (secondary)** for AppSec Invicti/SonarQube; **AHS/FNA AVS** for inherited platform responsibilities; **UV/other SecEng** for MDE; **UV and Jonathan** for inherited posture; ICAM, Splunk, DBA, Tenable/Tanium owners as shown below. Names are the reviewer's suggested contacts, not proof that a task has been accepted.
3. **Resolve the one-round response question.** Compare the *actual* POC update for each open control against the original request. Record **response received, adequate response, no response, or existing internal evidence sufficient**. Do not tell the reviewer most questions went unanswered until that count is confirmed.
4. **Apply the no-duplicate-gap rule.** The 2023 Auditable Events Form is a single tracked item (#3) if that is the sole missing evidence; cross-reference it instead of marking unrelated logging, SIEM and hunting controls Partial for the same reason.
5. **Complete five technical P0 workstreams:** WAF/ModSecurity; endpoint TLS/OS mapping; Windows VM MDE coverage; SQL Server 2022 findings; Tenable public exposure.
6. **Request/access Resource Graph only where appropriate.** Identify whether FNA AVS/shared subscriptions are visible and record the limitation; if not, use the AVS owner, vCenter/NSX and other authoritative tools rather than speculating from empty results.
7. **Mark finalized text accurately.** Change future tense ("will be marked") to documented past/present tense **only if approval and evidence are in hand**. Proofread column J without changing unsupported technical facts.
8. **Prepare the final-validation disposition.** Distinguish independently verified controls, inherited control attestation, unanswered prior requests and evidence-supported implementation gaps. Obtain reviewer sign-off.

## Detailed reviewer feedback and exact response plan

The following is grounded in the **November 10 reviewer screenshot**. "Reviewer's understanding" is not an independent observation of current STARS configuration.

| Reviewer item | What the reviewer directed | Handoff action | Priority |
|---|---|---|---|
| POC correction | AppSec (Invicti, SonarQube): primary **Dom**, secondary **JP**. | Change POC list and route scan follow-ups there. | **Immediate** |
| 2a. App-team responses | Reviewer suspects many requests were unanswered; **this is a question, not an established fact**. | Compare each actual Technical Party POC Updates cell to the question before asserting nonresponse. Record dates and exact requests. | **P0** |
| 2a. One annual round | One round of application-team annual-update questions is complete; proceed to finalization. | No second broad questionnaire. Escalate a specific safety-critical dependency or clarification to reviewer/owner if necessary. | **P0** |
| 2a. Gap threshold | A request for confirmation is not necessarily a gap. | Classify separately: confirmed control, inherited control, clarification, no response, and evidence-supported missing control. | **P0** |
| 2b. Column J grammar | Spelling and grammar check requested for column J. | Proofread capitalization, control nouns, date/future tense, vendor names and duplicated text without changing technical assertions. | **P1** |
| 2c. AVS ownership | Cloud Platform Hardening (#12), Firewall/IDS/IPS (#14), Platform Audit Logging (#18), Cloud Platform Security Scanning (#29) belong to AVS platform provider; reviewer references inheritance from **AHS**. | Obtain AHS/AVS scope confirmation. STARS app team is not the implementing control owner. | **P1** |
| 2d. TLS | Use Invicti reports for TLS 1.3 observations; reviewer requires open item for unknown web servers or Windows Server 2016/2019. | Map URLs to actual TLS terminators and OS; preserve open status only for a specific unverified endpoint/unsupported protocol. | **P0** |
| 2e. WAF | Reviewer understands **Apache HTTP Server ModSecurity** is used for STARS. | Verify engine On/DetectionOnly, OWASP CRS, actual protected routes and logs; application-team confirmation still requested. | **P0** |
| 2f. Endpoint protection | Work with SecEng (e.g., UV) to verify all Windows STARS VMs are onboarded to Microsoft Defender for Endpoint. | Reconcile two independent inventories; record missing VM exceptions in Additional Evidence and reference them in results. | **P0** |
| 2g. Storage security | Reviewer believes STARS has no cloud-native Azure Storage Accounts because it operates VMware guest VMs. | If inventory proves absence, consider N/A for the *Azure Storage-specific* item; AVS/vSAN and SQL storage protection remain applicable. | **P1** |
| 2h. SQL database | Reviewer points to SQL Server 2022 findings in VM/Server Hardening. | Use Tanium and Tenable to identify SQL VM scope and actual database/server security findings. | **P0** |
| 2i. Public exposure | Use Tenable dashboards to identify publicly accessible STARS production assets and any others. | Expected public endpoints with documented business rationale can pass; unexpected exposure needs a specific finding. | **P0** |
| 2j. Password policy wording | Current comment says '**will be marked Fully Implemented**', implying unfinished validation. | When supported, change to present-tense completed observation; otherwise state exact missing proof. | **P1** |
| 2k. Posture inheritance | Reviewer cites eAuth and Splunk inheritance; suggests UV and Jonathan. | Check prior inherited determination rather than reopening the whole control; identify enforcement owner and any real exception. | **P1** |
| 2l. Logging duplication | If the only missing element is Auditable Events Form confirmation, document it solely under that item. | Cross-reference #3 in other rows; do not duplicate it or mark other controls Partially Implemented solely because of the same request. | **P0** |

## Current control-by-control triage (50 items)

**Source for recorded status:** October 30 screenshots, not a live November 19 export. The **priority and action** columns below apply the November 10 reviewer feedback. The application-team response and final validation must be reconciled before marking anything closed.

| # | Control | Previously reported status | Priority | Owner | Specific next step and evidence needed |
|---|---|---|---|---|---|
| 1 | Complete Inventory | Fully Implemented | **P1** | FNA AVS / asset owner | Match STARS guest VMs, software and SQL services to the SSP and current inventory. **Close with:** An approved, dated asset/owner inventory reconciled to STARS production scope. |
| 2 | Network Architecture | Partially Implemented | **P0** | FNA AVS network | Use updated AVS network diagram to identify STARS, OSA, ORA, DMZ/NSX, shared ingress and boundaries. **Close with:** The current diagram is reviewed and any differences from DISC-era SSP are tracked. |
| 3 | Auditable Events Form | Partially Implemented | **P0** | ISD Splunk + application owner | Identify exactly which 2023 Auditable Events Form elements remain unconfirmed; track once here. **Close with:** Form reviewed or no response documented; other logging entries only cross-reference this shared item. |
| 4 | Data Flow Diagrams | Partially Implemented | **P1** | STARS application / architect | Verify updated data-flow diagram depicts current FNA AVS application paths and sensitive data locations. **Close with:** Current diagram or specific change log; avoid repeating requests after annual response round. |
| 5 | Network Segmentation | Partially Implemented | **P1** | AHS / FNA AVS network | Verify segmentation through the AVS platform responsibility/evidence rather than sending an app-team configuration request. **Close with:** AHS/AVS segmentation and control-ownership attestation, scoped to STARS. |
| 6 | Use of GFE for Application Development | Partially Implemented | **P2** | STARS application / endpoint policy | Review existing GFE policy or approved development-device exception. **Close with:** Existing policy and one confirmed exception status; close if sufficient. |
| 7 | Change Control Board | Fully Implemented | **P2** | CCB / change control | Retain completed approved change record if its scope matches STARS. **Close with:** Recent signed/approved change and recorded reference. |
| 8 | Encryption in Transit | Partially Implemented | **P0** | AppSec (Dom/JP) / web admin | Check Invicti TLS per web URL, server OS/build, Apache/edge TLS termination and internal paths. **Close with:** Dated per-endpoint protocol evidence; note any Windows 2016/2019 Schannel limitation. |
| 9 | Encryption at Rest | Partially Implemented | **P1** | STARS DBA / AVS security | Separate vSAN datastore encryption from SQL TDE, PII fields and encrypted backups. **Close with:** Scoped encryption inventory/evidence with only remaining data-at-rest gap tracked. |
| 10 | PKI Management | Partially Implemented | **P2** | PKI / security architecture | Check policy applicability of customer-managed keys, existing PKI/cert management and exceptions. **Close with:** Documented key ownership and applicable requirement or waiver. |
| 11 | VM/Server Hardening | Fully Implemented | **P1** | SecEng + AVS host owner | Reconcile five VMs previously cited with current VM inventory and Nessus agent/scans. **Close with:** All current STARS guest OS hosts in authorized scanning and baseline evidence. |
| 12 | Cloud Platform Hardening | Partially Implemented | **P1** | AHS / AVS platform | Confirm inherited AVS hardening baseline evidence; do not treat as application-owned issue. **Close with:** Current AHS/AVS control evidence and the exact inherited scope. |
| 13 | Cloud Service Offerings | Partially Implemented | **P2** | STARS system owner | Confirm in-scope cloud service offerings and any non-Azure services; use existing SSP. **Close with:** Authorized service list with exceptions, if any. |
| 14 | Firewall/IDS/IPS | Partially Implemented | **P1** | AHS / AVS network | Confirm perimeter/IDS/IPS implementation and inheritance from AHS for AVS. **Close with:** Scope-specific network firewall/IDS evidence and owner acknowledgment. |
| 15 | Web Application Firewall | Fully Implemented | **P0** | STARS Apache web admin / application | Verify Apache ModSecurity module, active rules and blocking mode; map all STARS/OSA/ORA public paths. **Close with:** Actual ModSecurity and routing evidence; follow only for missing protection or bypass. |
| 16 | Least Privilege for IAM | Fully Implemented | **P2** | STARS roles / ICAM | Review role matrix and prior least privilege evidence before asking for more. **Close with:** Application and privileged scope shown to enforce least privilege or a specific defect. |
| 17 | SSO for Cloud Access (P Accounts) | Fully Implemented | **P2** | ICAM / privileged AVS admins | Resolve unrelated Tenable narrative with actual privileged SSO evidence. **Close with:** P-account authentication and allowed exceptions documented. |
| 18 | Platform Audit Logging | Fully Implemented | **P1** | AHS / AVS platform + Splunk | Confirm inherited platform audit logging and event ownership, not app responsibility. **Close with:** AHS/AVS source inventory and log forwarding assurance. |
| 19 | Host Audit Logging | Fully Implemented | **P1** | SecEng / Splunk / AVS guest owners | Check guest host audit logs and note whether only Auditable Events Form confirmation is missing. **Close with:** Host log evidence; Auditable Events cross-reference, not duplicate Partial status. |
| 20 | Database Audit Logging | Fully Implemented | **P1** | DBA / ISD Splunk | Reconcile database audit forwarding and detailed SQL events retained locally. **Close with:** Scoped SQL audit coverage and separate material missing event sources if any. |
| 21 | Application Audit Logging | Fully Implemented | **P1** | STARS app / Splunk | Confirm app/Tomcat logging; compare existing evidence with Auditable Events Form. **Close with:** Event source and retention verified; cross-reference shared audit-form request. |
| 22 | Endpoint Security/AV | Partially Implemented | **P0** | SecEng (UV) / AVS host owner | Reconcile ALL current Windows STARS VMs with Defender for Endpoint onboarding and sensor health. **Close with:** Matched inventory; any missing host in Additional Evidence, no unnecessary app-team follow-up. |
| 23 | Storage Security | Fully Implemented | **P1** | AHS / AVS platform + DBA | Validate reviewer statement of no cloud-native storage accounts and distinguish AVS storage obligations. **Close with:** Azure Storage service N/A only if scoped; other storage controls documented separately. |
| 24 | Database Security | Fully Implemented | **P0** | DBA + Tenable/Tanium | Use SQL Server 2022 results and identify database VMs and actual findings, remediation and audit scope. **Close with:** DB host inventory and current vulnerability results; unresolved issues have owners/dates. |
| 25 | Limiting Public Access | Fully Implemented | **P0** | Tenable / AVS network / application | Use Tenable public-exposure dashboard and confirm expected externally reachable production services. **Close with:** Exposure list with business justification; only unexpected or unprotected exposures are gaps. |
| 26 | Web Application Scanning | Fully Implemented | **P2** | AppSec (Dom primary; JP backup) | Check current Invicti target coverage and reports; no duplicate request when evidence exists. **Close with:** Authenticated web scan evidence and disposition for actual findings. |
| 27 | Operating System Vulnerability Scanning | Fully Implemented | **P1** | Tenable / AVS hosts | Reconcile authenticated OS scans with AVS guest VM inventory. **Close with:** Complete guest scan scope and documented exceptions. |
| 28 | Container Scanning | Fully Implemented | **P2** | STARS application / AVS | Confirm no containers; if none, mark a container-specific scanner item N/A. **Close with:** System inventory showing container workloads absent or scan evidence if present. |
| 29 | Cloud Platform Security Scanning | Fully Implemented | **P1** | AHS / AVS platform | Confirm inherited AVS platform security scanning and baseline report. **Close with:** AHS/AVS owner evidence with scope; do not demand app team manage it. |
| 30 | Static Application Security Testing | Fully Implemented | **P1** | AppSec (Dom/JP) | Check existing SonarQube and applicable Legacy/3.0 pipeline reports; correct unrelated backup narrative. **Close with:** Recent SAST reports and associated release gates, or a specific missing scope. |
| 31 | Code Repository | Fully Implemented | **P2** | STARS DevOps / FNA GitHub owner | Check already authorized repositories and protections, not copied backup description. **Close with:** Repo ownership, access and branch protection evidence if applicable. |
| 32 | Security Information Event Monitoring | Fully Implemented | **P1** | ISD Splunk | Verify SIEM detection and event sources; shared audit-form deficiency belongs at #3. **Close with:** Operational monitoring evidence and cross-reference; independent SIEM gap only if proven. |
| 33 | DevSecOps Tools | Fully Implemented | **P2** | AppSec (Dom/JP) / DevOps | Confirm security tooling and inherited pipelines; avoid unrelated role-based access narrative. **Close with:** Authorized DevSecOps tool list, pipeline config and tool status. |
| 34 | Multi-Factor Authentication | Partially Implemented | **P1** | OCIO ICAM/eAuth owner | Verify inherited phishing-resistant MFA scope and any non-PIV exception. **Close with:** Shared-control evidence with applicable user populations and exceptions. |
| 35 | Password Policy | Fully Implemented | **P1** | OCIO ICAM/eAuth | Change future tense 'will be marked' after sufficient identity policy evidence; check local exceptions. **Close with:** Completed ISD determination using current tense; exceptions documented if material. |
| 36 | PII Storage and Protection | Fully Implemented | **P1** | Privacy / STARS DBA | Confirm documented PII locations and encryption/access; current narrative appears to describe GPO passwords. **Close with:** Data protection evidence and corrected implementation references. |
| 37 | Federated Identity | Partially Implemented | **P2** | OCIO ICAM / app | Confirm federation is inherited and applies to STARS login paths; distinguish local credentials. **Close with:** Enterprise service reference and exceptions, if any. |
| 38 | Device Posture-Based Access | Fully Implemented | **P1** | OCIO eAuth/ICAM + UV/Jonathan | Locate prior inherited device posture/eAuth/Splunk determination, avoid reopening without a specific gap. **Close with:** Document prior inherited control and scope; verify named shared owners. |
| 39 | Software Asset Inventory Automation and Reconciliation | Fully Implemented | **P2** | AHS / AVS asset owner | Confirm current automated software inventory and reconciliation, not threat-hunting text. **Close with:** Inventory system reconciliation plus owner. |
| 40 | Threat Hunting | Partially Implemented | **P1** | ISD threat hunting / Splunk | If audit form is sole issue, link #3; check for independent threat-hunting scope gap. **Close with:** ISD hunter confirmation or specific missing telemetry/hunt enrollment. |
| 41 | SDLC Security Capabilities | Fully Implemented | **P2** | AppSec (Dom/JP) / DevOps | Verify existing SDLC security testing reports and avoid second generic application-team round. **Close with:** Report and pipeline references with version coverage. |
| 42 | Vulnerability Management | Fully Implemented | **P1** | STARS vulnerability owner | Review daily findings, current SLA tracker and remediation evidence; log true overdue risks. **Close with:** Open findings with priority, owners and remediation dates or no deficiency. |
| 43 | Attribute Visibility/Analytics | Partially Implemented | **P2** | ISD analytics / SOC | Avoid duplicate Auditable Events Form gap; confirm real attribute analytics independently if needed. **Close with:** Evidence of analytics or explicitly unsupported capability, not assumed Partial. |
| 44 | Identity Risk Profile | Partially Implemented | **P2** | OCIO ICAM/eAuth | Distinguish identity assurance requirements from risk profiling; use existing ICAM evidence. **Close with:** Shared-control scope or specific risk automation issue documented. |
| 45 | Automated Access Revocation | Partially Implemented | **P1** | ICAM / app account owner | Review HR-linked disablement and app/SQL role removal; confirm only if a real unaddressed gap. **Close with:** Offboarding workflow evidence or specific unrevoked entitlement. |
| 46 | Database Backup | Not Applicable | **P1** | FNA AVS DBA / continuity | Maintain PaaS-specific N/A if justified, while checking guest SQL backups under CP-9. **Close with:** Current backup/restore evidence; do not mark all SQL backup controls N/A. |
| 47 | Log Alerts for Policy Changes | Partially Implemented | **P2** | AHS / Splunk | Verify significant policy change alerts in AVS/NSX/Splunk using shared services. **Close with:** Existing alert evidence or discrete missing rule. |
| 48 | Alert Email Address | Partially Implemented | **P2** | ISD Splunk | Identify actual security alert distribution lists with owner and last test. **Close with:** Current approved recipient evidence; no duplicate broad app email. |
| 49 | Diagnostic Logs are not enabled | Partially Implemented | **P2** | AHS / AVS monitoring | Distinguish App Service-specific diagnostic requirement from VMware/guest syslogs. **Close with:** Appropriate N/A only for App Service-specific text, with VMware diagnostics addressed elsewhere. |
| 50 | Other | Partially Implemented | **P2** | ISD / STARS app | Check existing POA&M/exception register for truly additional items. **Close with:** Close without generic extra questionnaire if none is documented. |

## Technical deep dives: what the teammate should actually do

### A. WAF: Apache ModSecurity, not automatically an Azure WAF resource

**Known from the reviewer:** STARS is understood to use `mod_security` with Apache HTTP Server. This is a **specific plausible WAF implementation**, not final proof. The earlier October 30 WAF note focused on Cisco ASA/perimeter firewalls and incorrectly left the impression that only an Azure Application Gateway WAF could satisfy the control.

**Validate internally before contacting the application team:** Ask for approved, read-only evidence of (1) Apache ModSecurity installed/loaded and active on relevant STARS web servers, (2) the effective `SecRuleEngine` setting, (3) OWASP Core Rule Set and locally approved rules loaded, (4) which STARS, OSA and ORA hosts/URLs traverse those Apache instances, (5) whether rules run in blocking mode, and (6) recent ModSecurity audit events and exceptions.

- `SecRuleEngine On`: inspection with disruptive rules enabled, subject to the active rules; **DetectionOnly** typically observes rather than blocks; **Off** is not an enforcing WAF.
- A virtual host not routed through ModSecurity is **not covered** just because another Apache instance has it.
- Do not run attack payloads or invasive scans to prove behavior without application-owner approval. Existing configuration exports/logs should be enough for the first pass.
- Resource Graph can find an *Azure-managed WAF resource* if accessible, but **cannot inspect an Apache module configured inside an AVS guest VM**.

**Suggested initial/final validation text, pending confirmation:**
> **2026-11-19 ISD (draft):** ISD understands STARS uses Apache HTTP Server with ModSecurity as its web application firewall. Confirmation is pending regarding active rule enforcement and protection of all applicable STARS, OSA and ORA web endpoints. No conclusion regarding missing WAF coverage has been established solely from the absence of an Azure WAF resource.

**Closure:** If AppSec/application owner confirms the actual effective WAF rules and traffic coverage, document this control as implemented according to its own criteria. If a route bypasses WAF or the engine is inactive, record the precise affected route and risk instead.

### B. Encryption in Transit: Invicti, TLS termination and web-server versions

**Known from the reviewer:** Check current Invicti scan results for the TLS 1.3 protocol reported per relevant web endpoint. The reviewer expects this to remain open if not all web servers are covered or if Windows Server 2016/2019 web servers have unresolved TLS 1.3 support.

**Technical distinction:** Microsoft's **Windows Schannel** supports TLS 1.3 starting with Windows Server 2022; Windows Server 2016/2019 do not natively provide TLS 1.3 through Schannel. An Apache/OpenSSL implementation or edge proxy can negotiate TLS 1.3 independently, so the server OS alone does not establish what an **external browser** sees. Similarly, a TLS 1.3 scan at the public edge does not prove the **backend** hop also uses TLS 1.3.

**Specific evidence to collect:** Inventory of STARS public web URLs/OSA/ORA, their actual TLS termination components, Invicti scan run dates and observed protocol/cipher, Windows/Linux server OS, and backend TLS policy for each relevant path. No need to demand TLS 1.3 from a backend if the actual approved checklist standard is TLS 1.2 minimum, unless the reviewer has confirmed a separate mandatory TLS 1.3 policy.

**Draft wording:**
> **2026-11-19 ISD (draft):** The Invicti scan results should be used to document negotiated TLS versions for each applicable STARS public web endpoint. TLS configuration for any remaining web servers, including those running Windows Server 2016 or 2019 where Schannel does not natively support TLS 1.3, remains subject to endpoint-specific validation.

**Closure:** Complete verified endpoint mapping and record whether all applicable paths meet the **actual enforced policy**, not an assumed TLS 1.3 requirement. Keep only genuinely uncovered or unsupported paths open.

### C. Endpoint Security: all Windows guest VMs and MDE

**Known from reviewer:** SecEng, including UV, should confirm all **STARS Windows VMs** are onboarded to Microsoft Defender for Endpoint (MDE). Missing VMs go to **Additional Evidence** with a reference in final validation.

**Safe read-only validation:**
1. From FNA AVS/vCenter or the approved system inventory, obtain the current STARS Windows guest VM list (the earlier reviewer cited **five** VMs onboarded to Nessus, but that is not proof of the complete Windows inventory).
2. From Microsoft Defender security portal **Device inventory**, obtain scoped device name, OS version, onboarding state, sensor health and last-seen state.
3. Match records one-to-one and distinguish missing, renamed, retired, Linux and Windows devices. Do not use only aggregate dashboard numbers.
4. For missing Windows VMs, identify host owner, remediation/ticket and approved exception; refer to the discrepancy as a **specific MDE enrollment gap**.
5. Do not confuse Nessus/Tenable onboarding, Tanium and MDE onboarding: they are separate systems.

**Draft completion language:**
> **2026-11-19 ISD (draft):** SecEng will reconcile the current STARS Windows virtual-machine inventory against Microsoft Defender for Endpoint onboarding and sensor-health status. Any missing in-scope Windows hosts will be documented in Additional Evidence and cross-referenced here. This control's disposition will be based on confirmed host coverage.

### D. Database Security: SQL Server 2022, Tanium, Tenable and SQL DBA

**Known from reviewer:** STARS has **SQL Server 2022 results** referenced in the VM/Server Hardening review. Use **Tanium and Tenable** to locate affected database hosts and determine open security findings.

**Check:** Which guest VMs run SQL Server 2022; SQL build/patch level (not just major version); Tenable plugin findings with scan dates/credentialed status; Tanium patches; secure admin/service accounts; DB audit forwarded to Splunk versus SQL/local events; SQL/vSAN encryption; backed-up database and restoration evidence.

**Do not conclude:** The presence of SQL Server 2022 or a Tenable result does **not** mean the database control is defective. The issue is whether there is a current unsupported version, misconfiguration, open overdue vulnerability, ineffective SQL audit, or other specific unmet requirement.

**Closure:** Map each actual finding to a ticket, fix, approved deviation or remediation timeline. Do not ask for another generic database security description if Tanium/Tenable and DBA can provide the data.

### E. Limiting Public Access: authorized exposure versus unexpected exposure

**Known from reviewer:** Use the **Tenable dashboard** to determine what STARS production or other assets are publicly accessible. If the only public services are intentionally external-facing and already justified, the reviewer favors passing the control; otherwise state exactly which unknown exposure requires confirmation.

**Verify:** External host/IP scope in the Tenable asset/exposure view; match to FNA AVS approved ingress/load balancer/OSA/ORA endpoints; account for backend SQL management access; identify which public endpoints are actually needed by state agencies or other authorized users; check filtering and access requirements.

**Draft wording if appropriately supported:**
> **2026-11-19 ISD (draft):** Available Tenable exposure and FNA AVS network evidence identifies the approved publicly accessible STARS entry points. Those externally accessible services support documented business functions, while backend services are subject to separate restrictions. No additional public-access deficiency was identified in the reviewed scope.

Use this **only when evidence actually supports all parts of the statement**. If the inventory does not fully establish all exposed routes, document the exact unresolved endpoint.

### F. AVS inherited controls: assign to AHS, not the app team

**Four reviewer-designated AVS items:** #12 Cloud Platform Hardening, #14 Firewall/IDS/IPS, #18 Platform Audit Logging, #29 Cloud Platform Security Scanning.

**Action:** Review responsibility matrix and obtain available AHS/AVS artifact or the current control owner attestation. Record what is inherited, from whom, and where it applies to STARS. **Do not automatically mark all four Fully Implemented simply because they are inherited.** Their actual completion depends on documented inherited scope and required additional application responsibilities.

**Draft statement:**
> **2026-11-19 ISD (draft):** This control is implemented through the applicable FNA AVS platform/shared-service control owner, identified by the reviewer as AHS. STARS application personnel are not the primary implementer. ISD will reference current inherited-control evidence and document any uncovered application-specific requirement.

### G. Storage Security: distinguish cloud-native account requirement from all storage

**Reviewer position:** STARS is comprised of VMware virtual machines and, to the reviewer's knowledge, does **not** deploy Azure-native Storage Accounts.

**Validate:** Is the checklist row specifically a cloud storage-account control or does it say generally "Storage should have security protection"? Current AVS/vSAN datastore, guest storage, SQL files and backup media are still relevant to general storage protection. Confirm there is no separate Azure Storage account in **the authorized STARS inventory**, not merely an empty Resource Graph result in inaccessible subscriptions.

**Disposition:** **Not Applicable** may be appropriate only to a narrowly scoped native Azure Storage-service control with sufficient scope evidence. Otherwise record the shared AVS/vSAN/guest security controls or actual gap.

### H. Identity, password policy and posture inheritance

- **Password Policy:** The reviewer saw "This item **will be marked** Fully Implemented" because STARS uses OCIO ICAM/eAuth. If documentation is sufficient, change to **"ISD validated that ... is implemented ..."** in present/past tense with the actual service/evidence. Do not claim completed approval before review.
- **Device Posture-Based Access:** Reviewer says this was treated as inherited from eAuth and Splunk and recommends checking with UV/Jonathan. Splunk may supply visibility, but a posture **access decision** requires an enforcement mechanism. Review the *existing inherited-control assessment* and avoid demanding an entirely new app-team process unless a specific requirement is not met.
- **Multifactor and local passwords:** ICAM/eAuth phishing-resistant MFA can be inherited for relevant populations, but check any temporary username/password and local administrative accounts separately when those are in scope.

### I. Auditable Events and logging: one primary gap, clear cross-references

**Reviewer instruction:** If the only unresolved item is the **2023 Auditable Events Form confirmation**, document it **once under #3 Auditable Events Form**. In Platform/Host/Database/Application Audit Logging, SIEM, Threat Hunting and Attribute Visibility, reference that one open item without repeating it or changing every control to Partial for the same reason.

This does **not** mean an unrelated independent deficiency, such as a confirmed absent required log source or detection, should be ignored.

**Cross-reference language:**
> **2026-11-19 ISD (draft):** The control's available implementation evidence has been reviewed. The remaining Auditable Events Form update is tracked under **#3** and is not duplicated here. No additional control-specific logging deficiency has been established from that document request alone.

### J. Finalization with no second broad annual application-team round

1. Verify each requested response actually arrived or not; do not assume from the screenshot.
2. If adequate evidence already exists, record **Verified / inherited as applicable** without calling it a gap.
3. If no application response arrived but evidence from existing reports is sufficient, note the missing response **as a process fact**, then finalize on evidence.
4. If a required control is truly unsupported, state the **exact missing implementation/evidence**, owner and risk; avoid copying a generalized "need confirmation" into every cell.
5. Avoid another broad application-team question round. Route security-critical exceptions or clarification through the reviewer and responsible owner.
6. Complete grammar review of **column J**, remove unsupported future-tense statements and duplicate notes, then obtain final reviewer authorization.

## Final-validation disposition decision tree

```text
Start: Is the control owned by STARS app or inherited AVS/enterprise service?
  -> Inherited: identify AHS/ICAM/SOC owner and scope evidence.
  -> App-owned: use existing application documentation and tool results.

Does sufficient evidence satisfy this specific control objective?
  -> Yes: document implementation and source; do not invent a gap.
  -> Partially: identify which requirement is actually missing and why it matters.
  -> Unknown: check the one annual response and existing evidence, then record
              the precise evidence limitation without automatically marking Partial.

Is the only remaining issue the Auditable Events Form?
  -> Yes: cross-reference #3; do not duplicate gap in multiple controls.
  -> No: record a genuine independent issue where substantiated.

Has the app already had the annual response opportunity?
  -> Yes: do not issue a second generic annual questionnaire. Finalize using
          existing evidence, nonresponse note, or reviewer-approved escalation.
```

## Copy-ready final validation phrase bank

**1. Verified with available records**
> **2026-11-19 ISD:** Reviewed [artifact/system/report and date]. This supports implementation of [control mechanism] for the identified STARS/FNA AVS scope. No additional control-specific deficiency was identified in the reviewed evidence.

**2. Inherited platform control**
> **2026-11-19 ISD:** [Control name] is implemented through [AHS/AVS platform owner], as supported by [current source]. The STARS application team is not the primary implementing party. The inherited scope was reviewed for applicability to STARS.

**3. Application team provided no response (only after checking)**
> **2026-11-19 ISD:** The application team did not provide an update to the [specific dated request] during this annual review cycle. ISD evaluated the previously available [SSP/SOP/tool report] evidence. The final control determination is [reasoned result], with [specific evidence limitation] recorded if applicable.

**4. Confirmation requested, no proven technical gap**
> **2026-11-19 ISD:** Available documentation indicates [implemented mechanism]. A scope clarification remains pending; the current evidence does not establish that the underlying security function is absent.

**5. Actual evidence-supported implementation gap**
> **2026-11-19 ISD:** [Source, date] demonstrates [precise missing protection or failed requirement] for [specific STARS component]. This does not satisfy [the checklist control]. The issue is tracked as [ticket/POA&M/exception] under [owner], pending [remediation].

**6. Auditable Events cross-reference**
> **2026-11-19 ISD:** Existing [logging/SIEM/hunting] evidence has been reviewed. The outstanding Auditable Events Form confirmation is tracked once under control #3 and is not considered an additional independent control deficiency unless separate evidence demonstrates one.

**7. Password policy, no future tense**
> **2026-11-19 ISD:** STARS uses enterprise OCIO ICAM/eAuthentication for applicable user authentication. The supporting shared-control documentation was reviewed, and the password-policy determination is [approved status]. Any uncovered local/service account exceptions are documented separately.

**8. WAF after ModSecurity verification**
> **2026-11-19 ISD:** The STARS application web servers use Apache ModSecurity with [verified engine mode and rules]. The implementation covers [verified URL/component scope], based on [approved evidence]. [If needed: Any unprotected path is recorded separately.]

**9. MDE Windows VM coverage**
> **2026-11-19 ISD:** SecEng reconciled [number] in-scope Windows STARS VMs against Microsoft Defender for Endpoint device inventory dated [date]. [Number] are onboarded and healthy; [number] exceptions are listed in Additional Evidence with assigned owners.

**10. Public access expected**
> **2026-11-19 ISD:** The reviewed Tenable exposure inventory identifies [specified externally accessible production services] as documented STARS application entry points. Public access is required for [validated purpose]; [specific access restrictions] protect other services. No unauthorized exposure was identified within the reviewed scope.

**11. Storage scoped Not Applicable**
> **2026-11-19 ISD:** STARS uses FNA AVS guest VM storage and does not deploy [specified Azure-native storage service] within the documented application boundary. The [narrowly scoped] cloud-native requirement is Not Applicable; AVS/SQL backup, storage protection and encryption are assessed under the relevant remaining controls.

## Handoff timetable

| When | Deliverable | Definition of done |
|---|---|---|
| **Today, Nov 19** | Transfer workbook, current evidence, 11/10 feedback, open-item response review, contacts, and this GitHub handoff | Teammate can locate every source and understands there is no automatic second application response round |
| **Next available workday** | Confirm P0 owners and run read-only inventory access checks; reconcile POC responses | P0 items have named owner, source/blocked access, target validation date |
| **First week of coverage** | Resolve WAF/TLS, MDE, SQL/Tenable and public-exposure evidence; determine inherited AHS scopes | Each P0 item has either verified evidence or a specific bounded blocker; no broad generic questions |
| **Second week of coverage** | Consolidate cross-referenced Auditable Events gap, proofread column J, update final validation disposition | No duplicates, appropriate statuses, documented exception/POA&M evidence and reviewer review queue |
| **Before final sign-off** | Reviewer approval and archive | Final decisions based on evidence, no-response facts verified, updated workbook version recorded |

## Live tracker template (maintain outside the static file)

| Field | Instruction |
|---|---|
| Control #, exact title | Keep the original STARS checklist control name |
| Priority / implementing owner | P0/P1/P2 and actual application/AHS/ICAM/SOC owner |
| Initial request + date | Do not merge unrelated requests |
| Application-team response | Answered/adequate, answered/inadequate, no response, or not requested |
| Independent evidence | Internal source/date and actual control scope |
| Outcome | Verified, Inherited and validated, Narrowly N/A, Specific control gap, Unresolved due to evidence |
| Reviewer-approved final text | Link to worksheet entry |
| Follow-up task owner / due date | Only for remaining discrete work |
| Closure reference | Evidence, ticket, POA&M, approved exception or finalized no-response note |

## References

**User-provided/review artifacts**
- November 10 reviewer screenshot: `IMG_689739C7-DB87-45E7-96BA-898DEFB0A499.jpeg` supplied in the handoff discussion. The screenshot image itself is not stored in the repository; this document transcribes its action items.
- [STARS security checklist, 50-control initial review from 14 screenshots](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_security_checklist_initial_validation_review_2026-10-30.md). **Historical working draft**.
- [Azure Resource Graph and FNA AVS validation playbook](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_avs_read_only_resource_graph_playbook_2026-11-19.md).
- The authoritative final evidence is the current internal STARS security engineering checklist (Initial Validation Results and Technical Party POC Updates), the SSP and SOPs, and the actual approved reports. Those are not embedded here.

**Official external technical documentation**
- [Microsoft Resource Graph permissions](https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview)
- [Microsoft AVS guest VM visibility and Arc](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/azure-vmware/eslz-management-and-monitoring)
- [ModSecurity project and enforcement configuration](https://modsecurity.org/docs/3-reference-manual/3-2-configuration-directives/)
- [Windows Schannel protocol availability](https://learn.microsoft.com/en-us/windows/win32/secauthn/protocols-in-tls-ssl--schannel-ssp-)
- [Microsoft Defender for Endpoint device inventory](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview)

**Security caution:** Do not add live private server/IP inventories, detailed exposed vulnerabilities, credentials, incident investigation data or sensitive architecture diagrams to this repository. Refer to authorized internal evidence locations by access-controlled links or redacted identifiers.
