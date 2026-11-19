# STARS Security Engineering Checklist: Updated PDF Evidence and Final Validation Handoff

**Prepared:** 2026-11-19 | **Status:** Working review package for peer handoff  
**Authoritative source reviewed:** User-provided **Scanned Documents.pdf**, 14 image-only pages, supplied November 19, 2026. **This newer PDF supersedes the October 30 screenshot-based draft for observed notes and dates.**  
**System environment:** STARS on **FNA Azure VMware Solution (AVS)**. Earlier DISC/CEC descriptions are historic or possible shared-service inheritance and require scope reconciliation.  
**Reviewer instructions:** Michael's November 10 feedback (12 numbered subtopics, plus process/POC changes).  
**Prior baseline:** [Previous 50-control notes](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_security_checklist_initial_validation_review_2026-10-30.md) (historical, not the source of current statuses).  
**Read-only validation guide:** [FNA AVS Resource Graph playbook](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_avs_read_only_resource_graph_playbook_2026-11-19.md).  
**Companion tracker:** [STARS updated checklist finalization tracker](./stars_updated_checklist_handoff_tracker_2026-11-19.csv).

> **Evidence discipline:** We examined the newest 14-page scanned source, including its current 2026-11-06 and 2026-11-09 ISD validation comments. Some application-team responses were not provided, as confirmed by the user; the PDF itself does not include a complete answer-status register for every control. A missing response is a **process/evidence status**, not automatically a technical implementation gap. Before making final status changes, compare the current Technical Party POC Updates (column K as printed) and the authoritative working checklist. This file is deliberately more precise than the October handoff and does not automatically carry older requests forward.

## Critical changes discovered in the updated PDF

1. **The updated source is scanned pages, not a native workbook:** The PDF has 14 scanned image pages; there is no extractable text layer. The relevant text was read from the page images with an OCR-assisted pass. Any short quote or date needs final checking against the original source.
2. **Previous 2023 Auditable Events statement is outdated:** The new ISD notes explicitly describe the STARS Auditable Events Form as completed in **2025** (PDF p.6 and repeated p.10, p.12, p.13-14). The old handoff reference to 2023 should not be repeated as current.
3. **Latest scan does not expose every old checklist row:** The PDF does **not separately identify** Application Audit Logging (#21), Diagnostic Logs (#49), or Other (#50). They remain in the historical 50-control baseline only for reconciliation. The supplied scan individually evidences **47 controls**, not 50 confirmed current worksheet cells.
4. **Application team did not answer all requests:** Per current user confirmation, not all application-team questions received responses. The PDF shows multiple dated Action Required entries, but does not itself provide a complete per-item response-status export. Avoid claiming every request was unanswered. Verify against live Technical Party POC Updates, column K.
5. **Historical DISC statements are not current hosting evidence:** The source includes DISC/CEC descriptions in SSP narratives but also explicitly says AVS hosts Dev, INTEG, Demo, UAT and Production. Treat current environment as **FNA AVS**, and identify AHS/shared owners for platform controls per Nov. 10 reviewer direction.
6. **Tool presence is not the same as scope coverage:** Splunk/Tanium/Tenable/Invicti/SonarQube/ICAM/Defender integration is documented in ISD notes. Close each control on the applicable coverage and mechanism, not merely a product name. Equally, do not downgrade a control simply because formal application confirmation is outstanding.
7. **Do not duplicate Auditable Events form gap:** If the only unresolved logging, SIEM, analytics, hunting or alert issue is review of the 2025 Auditable Events Form, track it once under #3 and cross-reference it elsewhere. Keep genuinely separate missing event feeds, such as local-only Apache logs, distinct.
8. **Do not expose sensitive evidence in GitHub:** This markdown intentionally excludes hostnames, public/private IPs, detailed vulnerability/plugin/CVE lists, internal URLs and contact distribution addresses. Store such records in authorized internal evidence systems and refer only by approved artifact ID.

## Handoff readiness and proof of work completed

**Completed and available for peer use:** (1) reviewed all 14 pages of the updated peer-shared scan, (2) reconciled its 47 separately identifiable controls against the historical 50-row baseline, (3) extracted dated ISD validation narratives and identified items still requiring an application-team response or internal confirmation, (4) performed a technical reconciliation of the November 10 reviewer feedback, (5) separated AHS/AVS inherited infrastructure work from STARS application duties, (6) identified the specific dated vulnerability/scan findings that require immediate triage, (7) prepared per-control next actions, a ready-to-use disposition criterion, a source-page index and an editable tracker, and (8) retained read-only Azure/AVS discovery instructions without implying access to internal tenant services.

**Not completed or falsely claimed:** We did **not** enter the user's Azure tenant, vCenter, Microsoft Defender, Tenable, Splunk, SQL Server, SonarQube or Invicti. No unobserved remediation, waiver, original app-team response, or final reviewer approval is asserted. The current scanned PDF is not an independently searchable or editable live workbook.

### Current priority allocation

| Priority | Count of historical control references | Meaning |
|---|---:|---|
| **P0** | 8 | Immediate technical or finalization blockers: vulnerability findings, WAF, TLS, MDE, public exposure, SQL, and the shared Auditable Events decision |
| **P1** | 29 | Material validation, inherited-platform scope, crypto, inventory, backups and specific responses |
| **P2** | 13 | Confirmation/editorial, cross-references, or rows not present in this scanned export |

**P0 does not mean failed control.** It means the most consequential validation or disposition must be addressed first.

### Reviewer directions: exact implementation in this handoff

| Reviewer direction | How the teammate should apply it |
|---|---|
| POC ownership | Dom is primary and JP secondary for Invicti/SonarQube AppSec. Assign AVS inherited controls to AHS/AVS, and work with SecEng (UV) for MDE. |
| Annual-update process | Only one application-team response round. Verify which questions are unanswered, record the fact in final validation, and do not launch another broad questionnaire. |
| Gap definition | An adequate response awaiting confirmation is not a gap; a true implementation gap requires evidence of the missing control requirement. |
| Editing | Proofread Initial Validation column J, correct future-tense 'will be marked' language only when signed-off evidence is sufficient, and do not change technical facts. |
| Technical validations | Invicti for TLS 1.3; ModSecurity for WAF; MDE guest VM coverage; SQL Server 2022/Tenable/Tanium findings; Tenable public exposure. |
| Inherited controls | Cloud Platform Hardening, Firewall/IDS/IPS, Platform Audit Logging, and Cloud Platform Security Scanning are under AVS/AHS responsibility. |
| Logging | Do not repeat the 2025 Auditable Events Form request across every log/SIEM/hunting control; separate form status from independent missing required feeds. |

## P0 short list for teammate

| Control | What we already know from the current scan | One immediate action |
|---|---|---|
| #42 Vulnerability Management | November 6 Nessus: **1,191**, with **283 Critical** and **717 High**; SonarQube **7 vulnerabilities / 871 hotspots** | Verify open severity, affected unique assets, age, exception/remediation tickets |
| #11 VM/Server Hardening | July 23 STIG results across SQL, Windows, MongoDB, RHEL and Apache | Reconcile separate STIG findings to current Tenable/Tanium and owners |
| #15 WAF | OWASP CRS/Apache ModSecurity mentioned, Cisco ASA not sufficient alone | Verify ModSecurity engine, rules, protected STARS/OSA/ORA routes and bypasses |
| #8 Encryption in Transit | TLS 1.2-or-higher claim; reviewers want actual 1.3 evidence | Use Invicti and endpoint-to-terminator matrix |
| #22 Endpoint Security | MDE/Tanium reported | Match every in-scope Windows AVS VM to active healthy MDE sensor |
| #24 Database Security | SQL/PII and local audit details with known Server 2022 findings | Triaging SQL host builds, actual open findings and required audit/encryption |
| #25 Limiting Public Access | Public-facing OSA/ORA is legitimate, other exposure needs scoping | Use Tenable exposure inventory and approved network ingress |
| #3 Auditable Events Form | **2025** form and repeated app review request | Verify response once, map actual required logs, cross-reference all repetitions |

## Specific dated scanner evidence from the latest source

### 2026-07-23 STIG/compliance snapshot (PDF p.8)

This is a **historical STIG scan dataset**, not the same measurement as November 6 Nessus vulnerability totals. Findings may repeat across assets, checks or scanning technologies. Never add the counts below to the later Nessus total.

| Component named by ISD | Tenable High findings | Tenable Medium findings |
|---|---:|---:|
| SQL Server 2022 | 28 | 13 |
| Windows Server 2022 | 57 | 101 |
| Windows Server 2016 | 297 | 273 |
| Windows Server 2019 | 29 | 21 |
| MongoDB Enterprise Advanced 8.x | 748 | 442 |
| Red Hat Enterprise Linux 8 | 3,539 | 266 |
| Apache HTTP Server 2.4 on Unix | 112 | 15 |

**Reviewer request recorded:** Address applicable open findings, or document the risk and justification if remediation would adversely affect application functionality. Before reusing these as a current risk total, identify the affected guest/asset, scan credential quality, check ID, vulnerability exposure, actual remediation status and exception approval. Do not post raw scanner output to GitHub.

### 2026-11-06 vulnerability and application security results (PDF p.13)

| Tool / scan | Reported result | What the result does and does not prove |
|---|---|---|
| **Tenable Nessus** | **1,191 findings:** 283 Critical; 717 High; 181 Medium; 10 Low | Reported point-in-time findings. Does not alone prove unique affected hosts, overdue status, exploitable paths or absence of remediation/waivers |
| **Invicti, STARS ORA UAT** | 0 vulnerabilities, last scan **2026-11-01** | UAT target result; does not prove Production scan coverage |
| **Invicti, STARS UAT** | 0 vulnerabilities, last scan **2026-10-29** | UAT target result; scope and authenticated coverage still matter |
| **Invicti, STARS OSAWEB UAT** | 0 vulnerabilities, last scan **2026-10-22** | UAT target result; not necessarily all public applications |
| **SonarQube** | **7 vulnerabilities and 871 Security Hotspots**, scan **2026-11-06** | Hotspots require security review; they are not automatically 871 confirmed vulnerabilities |

**Arithmetic consistency:** 283 + 717 + 181 + 10 = 1,191. **Critical + High:** 1,000 *reported findings*, not a confirmed 1,000 unremediated exposures. Obtain a current filtered report, unique host and plugin/CVE mapping, due date, owner, and documented exceptions before asserting a compliance breach.

## Read-only investigations and evidence standards

### D01. Nessus and STIG vulnerability triage (P0)

**Documented basis:** The November 6 Nessus report lists 1,191 findings: 283 Critical + 717 High + 181 Medium + 10 Low. The July 23 STIG/compliance snapshot lists distinct product-specific High and Medium findings. These are different datasets and should not be summed or compared as equivalent unique vulnerabilities.

**Investigation for the teammate:** Obtain scan export date, last asset seen, plugin/CVE/affected app, scan credential status, unique affected guest, exploitability, vulnerability age, exception reference and remediation ticket. Reconcile SQL Server 2022, Windows, RHEL 8, MongoDB, Apache assets. Validate whether these are open and out of policy before labeling overdue. Do not paste raw host vulnerabilities into GitHub.

**Close when:** Close only with prioritized triage table, assigned owner for each real overdue item and approved exceptions or successful rescans.

### D02. SonarQube and Invicti (P0/P1)

**Documented basis:** November 6 SonarQube: 7 vulnerabilities, 871 Security Hotspots. Invicti: three UAT web/API targets report zero vulnerabilities on Oct 22, Oct 29 and Nov 1. SonarQube scans daily, Invicti monthly UAT, per implementation.

**Investigation for the teammate:** Have Dom/JP confirm actual code projects, reviewed hotspot rate, security gate, whether reported vulnerabilities are on new code, relevant service versions and remediation owners. Verify Prod DAST policy and whether UAT testing satisfies the required scan cadence. Hotspots are review items, not 871 verified exploit paths.

**Close when:** Record scan report links/date, true-positive dispositions, remediation/exception and Prod-vs-UAT coverage.

### D03. WAF/Apache ModSecurity (P0)

**Documented basis:** Source SSP mentions Cisco ASA and an OWASP Core Rule Set; AU SOP references web-server ModSecurity audit events retained in a local log and not presently forwarded to Splunk. Reviewer understands Apache ModSecurity is in place.

**Investigation for the teammate:** Check with Apache owner whether ModSecurity v2/v3 is loaded, effective SecRuleEngine is On/DetectionOnly/Off, which CRS rules are active, the vhost/route coverage for STARS/OSA/ORA, and whether the HTTP traffic bypasses enforcement. Confirm audit logs and where analysts review them.

**Close when:** If rule engine and applicable routes are verified, document the implemented WAF. If an actual unprotected public route exists, record just that route and business/security owner. Do not equate Cisco ASA with web application rules.

### D04. TLS 1.3 with older Windows builds (P0)

**Documented basis:** STARS report claims TLS 1.2 or greater at the front webservers, while relevant internal connections may include HTTPS and protected AJP. NIST SP 800-52r2 requires support for TLS 1.3; Microsoft Schannel in Windows Server 2016/2019 does not natively provide it.

**Investigation for the teammate:** Use Invicti scan evidence for the actual public TLS endpoints. Record Apache/OpenSSL, load balancer/proxy or Schannel termination and OS per path; check independently whether internal TLS paths satisfy the governing requirement. Do not conclude 1.3 support from a generic '1.2 or greater' sentence.

**Close when:** Complete URL-to-terminator matrix and any protocol modernization/exception plan. A public 1.3 handshake is not proof all backend hops use 1.3.

### D05. MDE/Tanium/CPOC Windows VM reconciliation (P0)

**Documented basis:** App says MDE and Tanium installed, but reviewer requests an inventory reconciliation for all Windows guests in FNA AVS.

**Investigation for the teammate:** Obtain guest inventory from vCenter/asset owner and filter Windows only. Cross-check Defender for Endpoint device inventory with last seen, Onboarding status, sensor health and name reconciliation. Use Tenable and Tanium only for cross-reference, not as substitutes for MDE.

**Close when:** Record count of in-scope Windows VMs and missing or unhealthy sensors. Put detailed host identifiers in Additional Evidence, not GitHub.

### D06. Database Security and SQL Server 2022 (P0)

**Documented basis:** July 23 compliance scan cites SQL Server 2022 High/Medium findings; source describes SQL audit/SSP key controls and Common DB login events not all entering Splunk.

**Investigation for the teammate:** Identify database guest(s) through authorized Tenable/Tanium inventory. Obtain SQL build/CU patch status, applicable findings, assigned DBA remediation, access privileges, SQL TDE/field encryption, audit forwarding and backup-recovery proof.

**Close when:** Escalate a confirmed unsupported build, overdue actionable finding or absent required audit as a specific issue with evidence and owner.

### D07. Public exposure (P0)

**Documented basis:** OSA/ORA are expected to support external users; that business purpose does not justify all assets being public. Source includes old IPs that may no longer match AVS routing.

**Investigation for the teammate:** Use authorized Tenable external exposure and actual AVS ingress map to identify intentionally public web endpoints, required restrictions and private databases/backends. Avoid public active scans without authorization.

**Close when:** Close if exposed endpoints match approved documented requirements; otherwise identify which extra asset is publicly reachable and why that is unacceptable.

### D08. Auditable Events Form and local-only audit logs (P0)

**Documented basis:** Form dated 2025 is repeatedly asked for review. The AU SOP explicitly distinguishes some local Apache, SQL and database table events from Splunk inputs, and there are possible contradictions with 'all logs' statements.

**Investigation for the teammate:** Check actual 2025 form and response status once. Build event-to-source matrix: local event, required AU category, Splunk sourcetype, retention, owner, approved local-only handling. Distinguish missing documentation from a missing required technical feed.

**Close when:** Avoid duplicating paperwork gap across #18,#19,#20,#32,#40,#43,#47. Log independent missing feeds only where their requirement and absence are demonstrated.

### D09. AVS inherited responsibility and permission limitations (P1)

**Documented basis:** Reviewer assigns #12,#14,#18,#29 to AHS/AVS. ISD notes repeatedly say they cannot inspect STARS assets in AVS subscription.

**Investigation for the teammate:** Check current tenant and subscription scoping in Resource Graph, but recognize VMware guests/NSX/ModSecurity may be invisible. Request AHS platform-assurance artifact or approved read-only access for platform-specific checks.

**Close when:** Record inheritance owner, exact scope, artifact and any not-inherited guest/application obligations; do not blame STARS app team for AHS controls.

### D10. Containers and OSA/ORA deployment (P1)

**Documented basis:** Updated PDF says 'containers are not in use within STARS, however they are in use to support deployment of OSA and ORA' while later ISD states Container Scanning will be N/A.

**Investigation for the teammate:** Ask the delivery owner whether these are build artifacts, temporary images, or deployed container workloads within the assessed security boundary. Identify image registries/scanners, boundary diagrams and scope decision.

**Close when:** Resolve contradictory descriptions before Not Applicable signoff. Do not allege container vulnerability without scope and scan evidence.

### D11. Identity and non-PIV contractors (P1)

**Documented basis:** STARS SOP cites IAL2/AAL2 and inherited eAuth/ICAM, but also states some nonbadged contractor investigators authenticate with eAuth username/password described as single factor.

**Investigation for the teammate:** Review current relying-party configurations and current OCIO ICAM assessment, actual population and approved exception requirements. Distinguish identity assurance (IAL), authentication (AAL), MFA and risk profiling; do not infer OCIO controls cover every non-USDA user without scope.

**Close when:** Document accurate inheritance and specific approved exception if relevant. Close password, MFA, federation, device posture and revocation separately based on their precise objective.

### D12. PII encryption and Azure/SQL backups (P1)

**Documented basis:** PII fields such as SSNs/DOB are described as encrypted. VM-level encryption is described as planned; CP/BIA include 96h recovery time and 24h recovery point for multiple functions. Database Backup is N/A because SQL Server is hosted on AVS.

**Investigation for the teammate:** Separate default AVS vSAN encryption, guest disk, SQL TDE/field encryption, key ownership, backup encryption, restore tests and applicable PaaS-specific requirements. Confirm owner and whether old DISC backup documentation still applies to AVS.

**Close when:** If a PaaS-only geo-redundant control is N/A, document that narrow rationale. SQL backup/restore and PII protection remain required under applicable controls.


## Complete control-by-control analysis (source-aware, all 50 historical references)

**How to read this register:** The first 47 source-confirmed controls come from the updated PDF. Three historical headings (**#21, #49, #50**) could not be separately identified in the supplied 14 pages, so these are **source reconciliation items**, not invented November validation results. Reported statuses in the table are from the **October 30 baseline** only; the new PDF is a flattened source narrative, not a validated live status workbook.

| # | Checklist control | Current PDF page(s) | Prior reported status (Oct 30 only) | Priority | Likely evidence owner | Next step |
|---|---|---|---|---|---|---|
| 1 | Complete Inventory | 1 | Fully Implemented | **P1** | AHS/AVS asset owner + STARS configuration manager | Reconcile vCenter and approved VM/OS/software list, SQL hosts, environments and owners. Close when versioned inventory is reviewed or the missing components are specifically documented. |
| 2 | Network Architecture | 1 | Partially Implemented | **P1** | AHS/AVS network + STARS architect | Close with a current architecture drawing and an explanation of any historical DISC references; record nonresponse if still unanswered. |
| 3 | Auditable Events Form | 1-6 | Partially Implemented | **P0** | ISD Splunk / STARS audit owner | Confirm receipt/nonresponse and reconcile AU SOP event matrix with current FNA Splunk sources, including audit coverage and retention. Cross-reference this control elsewhere rather than duplicating form gap. |
| 4 | Data Flow Diagrams | 6 | Partially Implemented | **P1** | STARS architect / application owner | Close with DFD version/date and any changes to internal, external, PII and interface routes; if response absent, document that fact. |
| 5 | Network Segmentation | 6-7 | Partially Implemented | **P1** | AHS/AVS network owner | Obtain NSX network segmentation/firewall/DMZ assurance or approved architecture and update the outdated hosting wording. |
| 6 | Use of GFE for Application Development | 7 | Partially Implemented | **P2** | STARS app development lead / endpoint-policy owner | Close with relevant policy or approved BYOD/vendor exception and note if the requested app response was not supplied. |
| 7 | Change Control Board | 7 | Fully Implemented | **P2** | STARS CCB / release owner | Keep approved CCB record and deployment/release linkage in internal evidence; no repeat app-team request absent a mismatch. |
| 8 | Encryption in Transit | 7 | Partially Implemented | **P0** | AppSec Dom (primary), JP (secondary); Apache/edge team | Per endpoint, record Invicti date, negotiated protocol, OS, TLS terminator, and separately backend transports. NIST 800-52r2 calls for TLS 1.3 support; do not demand exclusive 1.3 connections. |
| 9 | Encryption at Rest | 7 | Partially Implemented | **P1** | AHS/AVS platform + STARS DBA | Get AVS/vSAN encryption scope and database encryption status from platform/DBA; record the exact remaining requirement and approved change/timeline if any. |
| 10 | PKI Management | 7-8 | Partially Implemented | **P1** | PKI / USDA crypto authority / STARS data owner | Obtain applicable key management policy, key ownership, rotation/backup controls, and any documented exception. Close by layer rather than blanket yes/no. |
| 11 | VM/Server Hardening | 8 | Fully Implemented | **P0** | SecEng + Tenable/Tanium + AHS guest OS | Triage high-severity true positives; map software/guest/asset and finding to owner, fix/POA&M/accepted exception, and updated scan. Escalate confirmed overdue items. |
| 12 | Cloud Platform Hardening | 8 | Partially Implemented | **P1** | AHS/FNA AVS platform owner | Obtain control inheritance/scope, correct benchmark target/version and AVS/guest security baseline report. Change status only on evidence. |
| 13 | Cloud Service Offerings | 8-9 | Partially Implemented | **P2** | AVS system/authorization owner | Use approved service inventory; do not treat any missing reply as proof an unapproved offering exists. |
| 14 | Firewall/IDS/IPS | 9 | Partially Implemented | **P1** | AHS/FNA AVS network/security | Request current AVS/NSX and inherited network security evidence from owner, including STARS/OSA/ORA protected path and exceptions. |
| 15 | Web Application Firewall | 9 | Fully Implemented | **P0** | Apache STARS web owner + AppSec Dom/JP | Verify effective ModSecurity module, SecRuleEngine mode, CRS version/rules, protected hostnames across STARS/OSA/ORA, bypasses, and audit logs. Record a specific missing path only if evidenced. |
| 16 | Least Privilege for IAM | 9 | Fully Implemented | **P2** | STARS app access owner / ICAM | Validate existing Access Control SOP role matrix, privileged overrides and access review, then replace future tense with completed factual wording. |
| 17 | SSO for Cloud Access (P Accounts) | 10 | Fully Implemented | **P2** | OCIO ICAM/eAuth + privileged AVS admins | Record tenant/AVS administrator SSO population, MFA, exceptions and shared control evidence; close if suitable. |
| 18 | Platform Audit Logging | 10 | Fully Implemented | **P1** | AHS/AVS monitoring + ISD Splunk | Confirm current AVS log categories and source/retention evidence with Splunk/AHS. Track independent missing log feeds if identified. |
| 19 | Host Audit Logging | 10 | Fully Implemented | **P1** | FNA AVS guest OS + ISD Splunk | Reconcile OS/Apache/modsec required events with approved Splunk inputs, justify local-only categories where allowed, and cross-reference #3 only for form response. |
| 20 | Database Audit Logging | 10 | Fully Implemented | **P1** | STARS SQL DBA + ISD Splunk | Compare scoped SQL audit matrix, Common DB logs, local tables, and Splunk sourcetypes; capture exception/compensating review where needed. |
| 21 | Application Audit Logging | not separately located | Fully Implemented | **P2** | STARS application logging / reviewer | If present in the live workbook, import its exact wording and cross-reference #3 and host/application logging evidence. Otherwise mark absent from the supplied scan, not a control failure. |
| 22 | Endpoint Security/AV | 10 | Partially Implemented | **P0** | SecEng (UV) + AVS endpoint owner | Use vCenter authoritative Windows inventory vs Microsoft Defender device inventory (onboarding, sensor health, last seen). List missing hosts only in controlled Additional Evidence. |
| 23 | Storage Security | 10-11 | Fully Implemented | **P1** | AHS/AVS storage + STARS DBA | Check inventory and actual item description. Where applicable document vSAN/guest SQL file, backup, encryption, permission and media controls instead of demanding nonexistent Azure Storage settings. |
| 24 | Database Security | 11 | Fully Implemented | **P0** | STARS DBA + Tanium/Tenable | Map SQL VM, version/build, patches, Tenable findings, encryption, privileged logins, SQL audit/retention. Record only specific actual gaps and remediation owner. |
| 25 | Limiting Public Access | 11 | Fully Implemented | **P0** | Tenable asset team + AVS network + STARS owner | Reconcile externally visible assets with approved ingress/DMZ inventory and business rationale; record any unexpected public resources. |
| 26 | Web Application Scanning | 11 | Fully Implemented | **P1** | Dom primary / JP secondary (AppSec) | Attach approved scan summaries, target list, authenticated coverage and applicable Prod expectations, avoid redundant request where reports suffice. |
| 27 | Operating System Vulnerability Scanning | 11 | Fully Implemented | **P1** | Tenable/CPOC + AHS/AVS guest owners | Reconcile guest VM inventory vs Nessus assets; note any hosts missing or outdated scans and actual remediation status. |
| 28 | Container Scanning | 10-11 | Fully Implemented | **P1** | OSA/ORA delivery owner + AVS platform | Confirm runtime/build image inventory and container boundary. If in scope, verify image scanning; if not, add a defensible scoped N/A rationale. |
| 29 | Cloud Platform Security Scanning | 11 | Fully Implemented | **P1** | AHS/AVS platform security | Find shared inherited AHS evidence, Arc/Defender scope, benchmark applicability, and VM baseline scans. No generic second app-team request. |
| 30 | Static Application Security Testing | 11-12 | Fully Implemented | **P1** | Dom primary / JP secondary | Link approved SonarQube report, source repositories and quality-gate disposition; scan details also at Vulnerability Management. |
| 31 | Code Repository | 12 | Fully Implemented | **P2** | STARS GitHub / DevOps | Link approved FNA GitHub repository inventory and ownership; avoid exposing internal repository secrets or cloning confidential code into the handoff. |
| 32 | Security Information Event Monitoring | 12 | Fully Implemented | **P1** | ISD Splunk / application operations | Verify source list and operational alerts; place 2025 form follow-up solely at #3 and reference it here. |
| 33 | DevSecOps Tools | 12 | Fully Implemented | **P2** | STARS DevOps + Dom/JP | Document authorized toolchain, dependency/secrets scans and whether security findings gate releases; note unanswered original request if applicable. |
| 34 | Multi-Factor Authentication | 12 | Partially Implemented | **P1** | OCIO ICAM/eAuth + application access owner | Use signed shared control statement and actual populations/exceptions, avoid treating 'uses eAuth' alone as every-user MFA proof. |
| 35 | Password Policy | 12-13 | Fully Implemented | **P1** | OCIO ICAM + credential owner | Confirm enterprise password policy and privileged/SQL/service secrets, and document approved exception population, if any. |
| 36 | PII Storage and Protection | 13 | Fully Implemented | **P1** | STARS data owner / privacy / SQL DBA | Map PII stores, SQL crypto/TDE and app encryption, key ownership, backups and allowed access; scope any real missing protection. |
| 37 | Federated Identity | 13 | Partially Implemented | **P2** | OCIO ICAM/eAuth | Document relying-party flow for applicable users and local exceptions, then update future tense with approved disposition. |
| 38 | Device Posture-Based Access | 13 | Fully Implemented | **P1** | UV + Jonathan + OCIO ICAM/eAuth | Locate previous inherited decision and verify policy or shared-control scope. Retain original request only if no internal evidence resolves it. |
| 39 | Software Asset Inventory Automation and Reconciliation | 13 | Fully Implemented | **P2** | AHS/AVS asset owner + Tanium | Use Tanium inventory export and known guest list; note current owner and completion evidence. |
| 40 | Threat Hunting | 13 | Partially Implemented | **P1** | ISD Splunk / threat hunting | Ask ISD SOC whether STARS is within existing hunts/use cases, then cross-reference #3; record a distinct missing hunt only if found. |
| 41 | SDLC Security Capabilities | 13 | Fully Implemented | **P1** | Dom/JP + STARS DevOps | Verify dated tool reports, current scope and pipeline gates. Data is useful even if a no-response annotation remains. |
| 42 | Vulnerability Management | 13 | Fully Implemented | **P0** | STARS vulnerability owner + SecEng/DBA/AHS | Export current findings by unique asset/CVE/plugin and age, reconcile duplicates and historical STIG scans, and assign owners/tickets/exception statuses; include next review date. |
| 43 | Attribute Visibility/Analytics | 14 | Partially Implemented | **P2** | ISD SOC analytics / Splunk | Record actual analytics rule and field coverage or cross-reference #3, avoid duplicate 'gap'. |
| 44 | Identity Risk Profile | 14 | Partially Implemented | **P1** | OCIO ICAM/eAuth + identity assessor | Use current OCIO risk policy/assurance owner, confirm contractor population and required control; document exceptions if material. |
| 45 | Automated Access Revocation | 14 | Partially Implemented | **P1** | OCIO ICAM + STARS app roles/DBA | Confirm authoritative termination workflow and app/SQL role cleanup with existing SOP/ticket evidence; no broad new app request. |
| 46 | Database Backup | 14 | Not Applicable | **P1** | AVS backup/continuity + STARS SQL DBA | Confirm exact requirement scope, AVS SQL backup owner, current backup schedule/retention and verified restore against applicable RTO/RPO. Document scoped N/A only. |
| 47 | Log Alerts for Policy Changes | 14 | Partially Implemented | **P1** | AHS/AVS config monitoring + ISD Splunk | Verify applicable NSX/role/config change alert or inherited alerting control, then close or record a specific missing alert. |
| 48 | Alert Email Address | 14 | Partially Implemented | **P1** | ISD Splunk + STARS application contact owner | Check Splunk alert action/approved distribution list first; capture current recipients and ask responsible owner only to confirm accuracy. Record response status. |
| 49 | Diagnostic Logs are not enabled | **Not separately located** | Partially Implemented | **P2** | ISD reviewer / AVS platform | If present in live workbook, distinguish Azure App Service diagnostics from VMware/guest diagnostic feeds; otherwise annotate 'not supplied' only. |
| 50 | Other | **Not separately located** | Partially Implemented | **P2** | ISD reviewer | Confirm whether live workbook retains this row and import actual text only if present. |

### Individual source-based notes and final validation plans

#### 01. Complete Inventory

**Source:** Updated `Scanned Documents.pdf`, page(s) 1 | **Priority:** P1 | **Lead:** AHS/AVS asset owner + STARS configuration manager

**What the latest source actually says:** The updated implementation describes STARS/OSA/ORA components and states AVS hosting. Virtual machines are described in CP/SSP rather than a hardware inventory; a software spreadsheet is referenced in column O.

**Initial ISD validation/reviewer note:** 2026-11-09: Infrastructure Team asked to review inventory in Additional Evidence and provide updates.

**Assessment for final validation:** Do not discard the existing component documentation. Resolve whether the current AVS guest VM list is complete and consistent with the SSP/CM plan.

**Exact next action and closure evidence:** Reconcile vCenter and approved VM/OS/software list, SQL hosts, environments and owners. Close when versioned inventory is reviewed or the missing components are specifically documented.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 02. Network Architecture

**Source:** Updated `Scanned Documents.pdf`, page(s) 1 | **Priority:** P1 | **Lead:** AHS/AVS network + STARS architect

**What the latest source actually says:** The application narrative refers to VM diagrams in the contingency plan and SSP; current FNA AVS paths are not apparent from that reference alone.

**Initial ISD validation/reviewer note:** 2026-10-27: Application Team asked to review network diagram in Additional Evidence.

**Assessment for final validation:** Check whether that single annual request received an update; use the AVS owner to validate actual NSX/DMZ/OSA/ORA connections.

**Exact next action and closure evidence:** Close with a current architecture drawing and an explanation of any historical DISC references; record nonresponse if still unanswered.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 03. Auditable Events Form

**Source:** Updated `Scanned Documents.pdf`, page(s) 1-6 | **Priority:** P0 | **Lead:** ISD Splunk / STARS audit owner

**What the latest source actually says:** AU SOP Appendix A lists auditable events, 12 months active and 18 months cold retention for multiple categories. Examples indicate events marked Not Implemented or Not Applicable and some application/FNS Common DB events not centrally sent to Splunk.

**Initial ISD validation/reviewer note:** 2026-10-27: ISD says the Auditable Events Form was completed in 2025 and requests app-team review. This is the common outstanding form used in many other validations.

**Assessment for final validation:** Treat the 2025 form review as ONE coordinated issue. Distinguish missing form sign-off from separately evidenced missing required log sources.

**Exact next action and closure evidence:** Confirm receipt/nonresponse and reconcile AU SOP event matrix with current FNA Splunk sources, including audit coverage and retention. Cross-reference this control elsewhere rather than duplicating form gap.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 04. Data Flow Diagrams

**Source:** Updated `Scanned Documents.pdf`, page(s) 6 | **Priority:** P1 | **Lead:** STARS architect / application owner

**What the latest source actually says:** SSP Section 9 describes STARS data-flow and block diagrams, OSA/ORA external applications and REST/HTTPS interfaces to the core system.

**Initial ISD validation/reviewer note:** 2026-10-27: Application Team asked to review DFD in Additional Evidence.

**Assessment for final validation:** Existing SSP architecture is substantial, not an automatic missing-control finding. Verify it reflects the current AVS deployment.

**Exact next action and closure evidence:** Close with DFD version/date and any changes to internal, external, PII and interface routes; if response absent, document that fact.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 05. Network Segmentation

**Source:** Updated `Scanned Documents.pdf`, page(s) 6-7 | **Priority:** P1 | **Lead:** AHS/AVS network owner

**What the latest source actually says:** Implementation narrative cites DISC-era segmentation, while newer source elsewhere explicitly places development through Production in Azure AVS.

**Initial ISD validation/reviewer note:** 2026-10-27: Application Team asked to confirm AVS hosting and update segmentation description.

**Assessment for final validation:** Reviewer identifies this as an AVS/AHS infrastructure responsibility. Do not make STARS developers responsible for implementing NSX segmentation.

**Exact next action and closure evidence:** Obtain NSX network segmentation/firewall/DMZ assurance or approved architecture and update the outdated hosting wording.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 06. Use of GFE for Application Development

**Source:** Updated `Scanned Documents.pdf`, page(s) 7 | **Priority:** P2 | **Lead:** STARS app development lead / endpoint-policy owner

**What the latest source actually says:** The GFE row cites legacy STARS hosting/PII documentation but does not itself prove development-device policy.

**Initial ISD validation/reviewer note:** 2026-10-27: Application Team asked if GFE is used for development/maintenance.

**Assessment for final validation:** Retain one targeted annual request, but first check applicable USDA contractor/GFE policy and existing endpoint inventory.

**Exact next action and closure evidence:** Close with relevant policy or approved BYOD/vendor exception and note if the requested app response was not supplied.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 07. Change Control Board

**Source:** Updated `Scanned Documents.pdf`, page(s) 7 | **Priority:** P2 | **Lead:** STARS CCB / release owner

**What the latest source actually says:** STARS PIA and access-control narratives are in implementation; the ISD validation references a recent reviewed change.

**Initial ISD validation/reviewer note:** 2026-10-27: ISD states this will be marked Fully Implemented and cites a STARS CCB request approved October 22, 2026.

**Assessment for final validation:** This is strong existing process evidence. Replace future tense with completed verification wording only if approval evidence has been inspected.

**Exact next action and closure evidence:** Keep approved CCB record and deployment/release linkage in internal evidence; no repeat app-team request absent a mismatch.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 08. Encryption in Transit

**Source:** Updated `Scanned Documents.pdf`, page(s) 7 | **Priority:** P0 | **Lead:** AppSec Dom (primary), JP (secondary); Apache/edge team

**What the latest source actually says:** SSP states TLS 1.2 or greater enforced at webservers for STARS, OSA and ORA; internal flows use HTTPS and an AJP path protected by shared secret.

**Initial ISD validation/reviewer note:** 2026-10-27: Application Team asked whether TLS 1.2 or TLS 1.3 is enabled and for a TLS 1.3 timeline if not.

**Assessment for final validation:** Reviewer says use Invicti TLS results. Avoid treating TLS 1.2 as proof TLS 1.3 is impossible; Windows Schannel 2016/2019 cannot natively negotiate TLS 1.3, while Apache/edge may.

**Exact next action and closure evidence:** Per endpoint, record Invicti date, negotiated protocol, OS, TLS terminator, and separately backend transports. NIST 800-52r2 calls for TLS 1.3 support; do not demand exclusive 1.3 connections.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 09. Encryption at Rest

**Source:** Updated `Scanned Documents.pdf`, page(s) 7 | **Priority:** P1 | **Lead:** AHS/AVS platform + STARS DBA

**What the latest source actually says:** The app description explicitly says PII fields such as SSN/DOB are encrypted while VM-level encryption was not enforced, with ICB assessing options. PIA elsewhere claims all PII encrypted at rest.

**Initial ISD validation/reviewer note:** 2026-10-27: App team asked for estimated time until all applicable data is encrypted at rest.

**Assessment for final validation:** Separate guest/VM/vSAN datastore protection from SQL TDE, column-level PII encryption and backups. Do not conflate encrypted PII with fully encrypted entire VM scope.

**Exact next action and closure evidence:** Get AVS/vSAN encryption scope and database encryption status from platform/DBA; record the exact remaining requirement and approved change/timeline if any.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 10. PKI Management

**Source:** Updated `Scanned Documents.pdf`, page(s) 7-8 | **Priority:** P1 | **Lead:** PKI / USDA crypto authority / STARS data owner

**What the latest source actually says:** Source states STARS handles PII and asks about customer-managed keys, but cites historical DISC docs and unrelated code-scanning material.

**Initial ISD validation/reviewer note:** 2026-10-27: Application Team asked if PII resources are encrypted with USDA-managed customer-managed keys.

**Assessment for final validation:** Confirm whether the specific CMK requirement applies to AVS vSAN, SQL TDE, app field cryptography, or each. Microsoft-managed service encryption must not be equated with customer-managed key ownership.

**Exact next action and closure evidence:** Obtain applicable key management policy, key ownership, rotation/backup controls, and any documented exception. Close by layer rather than blanket yes/no.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 11. VM/Server Hardening

**Source:** Updated `Scanned Documents.pdf`, page(s) 8 | **Priority:** P0 | **Lead:** SecEng + Tenable/Tanium + AHS guest OS

**What the latest source actually says:** STIG compliance scan dated July 23, 2026 reports High/Medium findings for SQL Server 2022, Windows Server 2016/2019/2022, MongoDB 8.x, RHEL 8 and Apache 2.4.

**Initial ISD validation/reviewer note:** 2026-11-09: ISD asks application team to address applicable open findings or document remediation risk and justification.

**Assessment for final validation:** This is actual technical work, not a generic checklist questionnaire. Preserve scan-date separation from newer November Nessus results and avoid adding raw counts across tools as unique vulnerabilities.

**Exact next action and closure evidence:** Triage high-severity true positives; map software/guest/asset and finding to owner, fix/POA&M/accepted exception, and updated scan. Escalate confirmed overdue items.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 12. Cloud Platform Hardening

**Source:** Updated `Scanned Documents.pdf`, page(s) 8 | **Priority:** P1 | **Lead:** AHS/FNA AVS platform owner

**What the latest source actually says:** Narrative mostly discusses enterprise identity and legacy DISC backups, not an AVS baseline; ISD says it cannot access AVS subscription.

**Initial ISD validation/reviewer note:** 2026-10-28: ISD asks whether CIS 1.3.0 and ASC Default were implemented.

**Assessment for final validation:** Reviewer explicitly assigns Cloud Platform Hardening to AHS/AVS inherited platform responsibility; avoid asking app team to prove infrastructure it does not manage.

**Exact next action and closure evidence:** Obtain control inheritance/scope, correct benchmark target/version and AVS/guest security baseline report. Change status only on evidence.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 13. Cloud Service Offerings

**Source:** Updated `Scanned Documents.pdf`, page(s) 8-9 | **Priority:** P2 | **Lead:** AVS system/authorization owner

**What the latest source actually says:** Narrative spans legacy CEC and authentication descriptions rather than a definitive catalog of deployed cloud services.

**Initial ISD validation/reviewer note:** 2026-10-28: App Team asked to identify any additional cloud offerings beyond Azure.

**Assessment for final validation:** Document existing known FNA AVS platform and determine whether other agency-managed/SaaS services are in authorization scope.

**Exact next action and closure evidence:** Use approved service inventory; do not treat any missing reply as proof an unapproved offering exists.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 14. Firewall/IDS/IPS

**Source:** Updated `Scanned Documents.pdf`, page(s) 9 | **Priority:** P1 | **Lead:** AHS/FNA AVS network/security

**What the latest source actually says:** The implementation discusses DISC-era DMZ, FNS IDS and Cisco ASA perimeter, while also stating Dev, INTEG, Demo, UAT and Prod are on AVS.

**Initial ISD validation/reviewer note:** 2026-10-29: Application Team asked to confirm AVS hosting and update implementation statement.

**Assessment for final validation:** Reviewer says this control is under AHS/AVS shared infrastructure. Document actual current NSX/perimeter firewall/IDS scope rather than treat old DISC wording as current.

**Exact next action and closure evidence:** Request current AVS/NSX and inherited network security evidence from owner, including STARS/OSA/ORA protected path and exceptions.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 15. Web Application Firewall

**Source:** Updated `Scanned Documents.pdf`, page(s) 9 | **Priority:** P0 | **Lead:** Apache STARS web owner + AppSec Dom/JP

**What the latest source actually says:** Source cites Cisco ASA and traditional perimeter firewalls but does not prove effective Layer 7 WAF. Separate source text references OWASP Core Rule Set and ModSecurity audit logging on Apache.

**Initial ISD validation/reviewer note:** 2026-10-29: App Team was asked whether a WAF exists and, if so, details.

**Assessment for final validation:** Reviewer says STARS likely uses Apache HTTP Server ModSecurity. This is a plausible WAF; do not insist on an Azure WAF resource.

**Exact next action and closure evidence:** Verify effective ModSecurity module, SecRuleEngine mode, CRS version/rules, protected hostnames across STARS/OSA/ORA, bypasses, and audit logs. Record a specific missing path only if evidenced.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 16. Least Privilege for IAM

**Source:** Updated `Scanned Documents.pdf`, page(s) 9 | **Priority:** P2 | **Lead:** STARS app access owner / ICAM

**What the latest source actually says:** Source describes per-action view/update permissions and separate roles to limit access to sensitive PII.

**Initial ISD validation/reviewer note:** 2026-11-05: ISD proposes Fully Implemented; cites OCIO ICAM/eAuth and the STARS role model.

**Assessment for final validation:** Strong implementation description. IAM authentication is separate from app RBAC, so the role mapping is the control evidence here.

**Exact next action and closure evidence:** Validate existing Access Control SOP role matrix, privileged overrides and access review, then replace future tense with completed factual wording.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 17. SSO for Cloud Access (P Accounts)

**Source:** Updated `Scanned Documents.pdf`, page(s) 10 | **Priority:** P2 | **Lead:** OCIO ICAM/eAuth + privileged AVS admins

**What the latest source actually says:** Implementation excerpt is copied from Tenable vulnerability scanning, not P-account SSO.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented and states Azure AVS access uses eAuth and ICAM.

**Assessment for final validation:** Prefer inherited ICAM documentation and actual admin access method rather than copying unrelated Tenable evidence.

**Exact next action and closure evidence:** Record tenant/AVS administrator SSO population, MFA, exceptions and shared control evidence; close if suitable.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 18. Platform Audit Logging

**Source:** Updated `Scanned Documents.pdf`, page(s) 10 | **Priority:** P1 | **Lead:** AHS/AVS monitoring + ISD Splunk

**What the latest source actually says:** Implementation states OSA/ORA use containers for deployment and that application audits are forwarded through Splunk agents.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD says STARS onboarded to Splunk and repeats 2025 Auditable Events Form request.

**Assessment for final validation:** This is an AVS/AHS platform-owned control. Separate actual VMware/NSX platform log feeds from guest and app logs. Form request tracked at #3 only.

**Exact next action and closure evidence:** Confirm current AVS log categories and source/retention evidence with Splunk/AHS. Track independent missing log feeds if identified.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 19. Host Audit Logging

**Source:** Updated `Scanned Documents.pdf`, page(s) 10 | **Priority:** P1 | **Lead:** FNA AVS guest OS + ISD Splunk

**What the latest source actually says:** AU SOP lists required host events; web server access logs and ModSecurity audit logs are described as retained locally and not forwarded to Splunk.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD says Splunk receives logs and repeats the 2025 form request.

**Assessment for final validation:** Do not conclude all logs reach Splunk solely from generic onboarding; source identifies some local-only files. However, reviewer says not to double-count a form-only issue.

**Exact next action and closure evidence:** Reconcile OS/Apache/modsec required events with approved Splunk inputs, justify local-only categories where allowed, and cross-reference #3 only for form response.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 20. Database Audit Logging

**Source:** Updated `Scanned Documents.pdf`, page(s) 10 | **Priority:** P1 | **Lead:** STARS SQL DBA + ISD Splunk

**What the latest source actually says:** Current implementation asserts database logs forwarded to FNA Splunk across INTEG, UAT and Production; other AU SOP sections specify certain Common DB/SQL events are kept locally.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD states Splunk onboarding and repeats 2025 form review.

**Assessment for final validation:** Distinguish logs that are forwarded from transaction/query/login details that may not be. A real missing auditable event is different from paperwork status.

**Exact next action and closure evidence:** Compare scoped SQL audit matrix, Common DB logs, local tables, and Splunk sourcetypes; capture exception/compensating review where needed.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 21. Application Audit Logging

**Source:** Not separately identifiable in updated 14-page PDF | **Priority:** P2 | **Lead:** STARS application logging / reviewer

**What the latest source actually says:** A distinct Application Audit Logging heading was not found in the updated 14-page scanned export. Application logging appears within other controls, particularly AU SOP and webserver audit material.

**Initial ISD validation/reviewer note:** No separately identifiable new ISD entry in this PDF.

**Assessment for final validation:** Do not manufacture a response, status or omission; confirm whether the latest workbook intentionally excluded/merged the row.

**Exact next action and closure evidence:** If present in the live workbook, import its exact wording and cross-reference #3 and host/application logging evidence. Otherwise mark absent from the supplied scan, not a control failure.

**Response handling:** Do not recreate an absent row from the old draft as though it were in the current peer-reviewed scan. Ask the reviewer which live worksheet row, if any, contains this control.

#### 22. Endpoint Security/AV

**Source:** Updated `Scanned Documents.pdf`, page(s) 10 | **Priority:** P0 | **Lead:** SecEng (UV) + AVS endpoint owner

**What the latest source actually says:** App says RHEL/Windows STARS servers have Tanium and MDATP/MDE. No per-guest MDE sensor coverage is shown.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented based on CPOC Tanium and app-team MDE statement.

**Assessment for final validation:** Reviewer explicitly requests reconciling **all Windows guest VMs** with MDE; Tanium and Nessus enrollment do not substitute for MDE health.

**Exact next action and closure evidence:** Use vCenter authoritative Windows inventory vs Microsoft Defender device inventory (onboarding, sensor health, last seen). List missing hosts only in controlled Additional Evidence.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 23. Storage Security

**Source:** Updated `Scanned Documents.pdf`, page(s) 10-11 | **Priority:** P1 | **Lead:** AHS/AVS storage + STARS DBA

**What the latest source actually says:** Implementation narrative discusses event monitoring rather than storage controls. ISD notes lack of AVS asset access and asks about Azure Storage accounts.

**Initial ISD validation/reviewer note:** 2026-11-06: App Team requested updated storage description and whether storage accounts are public.

**Assessment for final validation:** Reviewer believes there are no separate Azure-native Storage Accounts. This may justify N/A for a service-specific requirement but not all VMware/SQL storage protection.

**Exact next action and closure evidence:** Check inventory and actual item description. Where applicable document vSAN/guest SQL file, backup, encryption, permission and media controls instead of demanding nonexistent Azure Storage settings.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 24. Database Security

**Source:** Updated `Scanned Documents.pdf`, page(s) 11 | **Priority:** P0 | **Lead:** STARS DBA + Tanium/Tenable

**What the latest source actually says:** AU SOP describes detailed SQL events and Common DB login/version tables not all sent to Splunk, plus restrictions on SQL administrators.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD asks updated database security description and confirmation of data-at-rest and CMK for PII.

**Assessment for final validation:** Reviewer directs use of SQL Server 2022 VM/Server Hardening results and Tenable/Tanium for host-specific issues.

**Exact next action and closure evidence:** Map SQL VM, version/build, patches, Tenable findings, encryption, privileged logins, SQL audit/retention. Record only specific actual gaps and remediation owner.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 25. Limiting Public Access

**Source:** Updated `Scanned Documents.pdf`, page(s) 11 | **Priority:** P0 | **Lead:** Tenable asset team + AVS network + STARS owner

**What the latest source actually says:** Implementation text is about Tomcat/Splunk audit, not public resource inventory.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD asks which resources have public access and why.

**Assessment for final validation:** Reviewer wants Tenable public exposure dashboard. Public STARS/OSA/ORA endpoints can be legitimate and pass if approved; unknown backend exposures cannot.

**Exact next action and closure evidence:** Reconcile externally visible assets with approved ingress/DMZ inventory and business rationale; record any unexpected public resources.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 26. Web Application Scanning

**Source:** Updated `Scanned Documents.pdf`, page(s) 11 | **Priority:** P1 | **Lead:** Dom primary / JP secondary (AppSec)

**What the latest source actually says:** UAT Invicti scans documented for STARS_ORA-UAT (Nov 1), STARS-UAT (Oct 29) and STARS OSAWEB-UAT (Oct 22), 2026.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented based on those UAT targets being onboarded.

**Assessment for final validation:** Meaningful evidence of UAT scans, not proof all Production web apps are DAST scanned. Verify if UAT-only coverage meets intended control/scanning policy.

**Exact next action and closure evidence:** Attach approved scan summaries, target list, authenticated coverage and applicable Prod expectations, avoid redundant request where reports suffice.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 27. Operating System Vulnerability Scanning

**Source:** Updated `Scanned Documents.pdf`, page(s) 11 | **Priority:** P1 | **Lead:** Tenable/CPOC + AHS/AVS guest owners

**What the latest source actually says:** Implementation text is mainly audit-log review, not host vulnerability scanning.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented because STARS is onboarded to Tenable Nessus.

**Assessment for final validation:** Use July and November scans as evidence, but confirm complete authorized host scope/credentialed scan coverage.

**Exact next action and closure evidence:** Reconcile guest VM inventory vs Nessus assets; note any hosts missing or outdated scans and actual remediation status.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 28. Container Scanning

**Source:** Updated `Scanned Documents.pdf`, page(s) 10-11 | **Priority:** P1 | **Lead:** OSA/ORA delivery owner + AVS platform

**What the latest source actually says:** One implementation entry says containers are used for OSA/ORA deployment; Container Scanning validation says STARS has no containers.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Not Applicable because STARS does not utilize containers.

**Assessment for final validation:** This is an evidence contradiction, NOT an automatic noncompliance finding. Resolve whether OSA/ORA deployment containers are in the STARS boundary or ephemeral build artifacts.

**Exact next action and closure evidence:** Confirm runtime/build image inventory and container boundary. If in scope, verify image scanning; if not, add a defensible scoped N/A rationale.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 29. Cloud Platform Security Scanning

**Source:** Updated `Scanned Documents.pdf`, page(s) 11 | **Priority:** P1 | **Lead:** AHS/AVS platform security

**What the latest source actually says:** Implementation discusses Splunk and administrator audit monitoring, not actual AVS platform security scanning; ISD cannot see AVS subscription.

**Initial ISD validation/reviewer note:** 2026-10-28: ISD asks about CIS 1.3.0 / ASC Default implementation.

**Assessment for final validation:** Reviewer allocates this to AHS/AVS platform/shared controls. Defender for Cloud availability does not prove every VMware guest is assessed.

**Exact next action and closure evidence:** Find shared inherited AHS evidence, Arc/Defender scope, benchmark applicability, and VM baseline scans. No generic second app-team request.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 30. Static Application Security Testing

**Source:** Updated `Scanned Documents.pdf`, page(s) 11-12 | **Priority:** P1 | **Lead:** Dom primary / JP secondary

**What the latest source actually says:** Old implementation begins with unrelated MariaDB backup discussion, but recent ISD note establishes SonarQube onboarding.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented; STARS codebase on SonarQube.

**Assessment for final validation:** Treat tool onboarding as supported; confirm current STARS/OSA/ORA code scope, scan date and security gate before finalizing any broader claim.

**Exact next action and closure evidence:** Link approved SonarQube report, source repositories and quality-gate disposition; scan details also at Vulnerability Management.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 31. Code Repository

**Source:** Updated `Scanned Documents.pdf`, page(s) 12 | **Priority:** P2 | **Lead:** STARS GitHub / DevOps

**What the latest source actually says:** Updated app response says USDA/FNA GitHub tracks STARS, OSA and ORA application/database code.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented, referencing app-team confirmation.

**Assessment for final validation:** This resolves the old backup-copy/paste concern for this control. Review branch/admin protections only if required by the checklist wording.

**Exact next action and closure evidence:** Link approved FNA GitHub repository inventory and ownership; avoid exposing internal repository secrets or cloning confidential code into the handoff.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 32. Security Information Event Monitoring

**Source:** Updated `Scanned Documents.pdf`, page(s) 12 | **Priority:** P1 | **Lead:** ISD Splunk / application operations

**What the latest source actually says:** Implementation discusses inherited IAL/AAL identity controls, while ISD says Splunk has system logs.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD records Splunk onboarding and repeats Auditable Events Form request.

**Assessment for final validation:** Audit-form confirmation alone does not establish a SIEM gap. But actual missing required logs/detection/alerts should be documented separately.

**Exact next action and closure evidence:** Verify source list and operational alerts; place 2025 form follow-up solely at #3 and reference it here.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 33. DevSecOps Tools

**Source:** Updated `Scanned Documents.pdf`, page(s) 12 | **Priority:** P2 | **Lead:** STARS DevOps + Dom/JP

**What the latest source actually says:** App states Jenkins CI/CD is used, and the broader checklist references SonarQube, Invicti, Tenable.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD asks what other DevSecOps tools besides Jenkins are used.

**Assessment for final validation:** Previous app-tool evidence may answer this without another general questionnaire. Clarify ownership/gates if material.

**Exact next action and closure evidence:** Document authorized toolchain, dependency/secrets scans and whether security findings gate releases; note unanswered original request if applicable.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 34. Multi-Factor Authentication

**Source:** Updated `Scanned Documents.pdf`, page(s) 12 | **Priority:** P1 | **Lead:** OCIO ICAM/eAuth + application access owner

**What the latest source actually says:** Implementation says MFA inherited from EAD, FNS I-GSS and ICAM.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented via OCIO ICAM/eAuth.

**Assessment for final validation:** Document inherited phishing-resistant MFA where applied, but scope of nonbadged contractor username/password access remains a separate question.

**Exact next action and closure evidence:** Use signed shared control statement and actual populations/exceptions, avoid treating 'uses eAuth' alone as every-user MFA proof.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 35. Password Policy

**Source:** Updated `Scanned Documents.pdf`, page(s) 12-13 | **Priority:** P1 | **Lead:** OCIO ICAM + credential owner

**What the latest source actually says:** AC SOP specifies AAL2 and PIV options; it also describes nonbadged contractor users on eAuth username/password single-factor.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented via OCIO ICAM/eAuth.

**Assessment for final validation:** Reviewer wants change 'will be marked' to completed wording when evidence supports it. Password policy is not identical to MFA; distinguish federated vs local account controls.

**Exact next action and closure evidence:** Confirm enterprise password policy and privileged/SQL/service secrets, and document approved exception population, if any.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 36. PII Storage and Protection

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P1 | **Lead:** STARS data owner / privacy / SQL DBA

**What the latest source actually says:** Current implementation cell references FNS I-GSS GPO password policies, not direct PII data protection. PIA/SSP elsewhere cite PII encryption and RBAC.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD asks if all PII is protected with USDA/FNA-managed CMKs instead of Microsoft PMKs.

**Assessment for final validation:** This is a control-description mismatch plus key-ownership question. Avoid assumption CMK applies to every encrypted layer.

**Exact next action and closure evidence:** Map PII stores, SQL crypto/TDE and app encryption, key ownership, backups and allowed access; scope any real missing protection.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 37. Federated Identity

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P2 | **Lead:** OCIO ICAM/eAuth

**What the latest source actually says:** SSP discusses external partner/public identities and federation, but references IA-5/IA-8 rows as Not Applicable in historical material.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented using OCIO ICAM/eAuth.

**Assessment for final validation:** Inherited enterprise federation may suffice; do not force app to redevelop OCIO identity controls.

**Exact next action and closure evidence:** Document relying-party flow for applicable users and local exceptions, then update future tense with approved disposition.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 38. Device Posture-Based Access

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P1 | **Lead:** UV + Jonathan + OCIO ICAM/eAuth

**What the latest source actually says:** Source includes HR-integrated account disablement and identity controls but little direct proof of device posture gating.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD asks application team whether Device Posture-Based Access is Not Applicable.

**Assessment for final validation:** Reviewer says prior determination inherited from eAuth and Splunk; check UV/Jonathan. Visibility in Splunk and posture enforcement are distinct.

**Exact next action and closure evidence:** Locate previous inherited decision and verify policy or shared-control scope. Retain original request only if no internal evidence resolves it.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 39. Software Asset Inventory Automation and Reconciliation

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P2 | **Lead:** AHS/AVS asset owner + Tanium

**What the latest source actually says:** Application implementation material mixes threat-hunting text; source ISD references Tanium's ability to discover installed software.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented through Tanium, with AVS assets managed by infrastructure.

**Assessment for final validation:** This is fairly supported by an existing discovery platform; reconcile actual coverage and asset baseline, not just tool capability.

**Exact next action and closure evidence:** Use Tanium inventory export and known guest list; note current owner and completion evidence.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 40. Threat Hunting

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P1 | **Lead:** ISD Splunk / threat hunting

**What the latest source actually says:** Historical SSP states USDA threat hunting/common control, but isn't proof the STARS source is actively included.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD records Splunk integration and repeats 2025 Auditable Events Form request.

**Assessment for final validation:** Reviewer says do not repeat AEF gap in hunting if that is the only open issue.

**Exact next action and closure evidence:** Ask ISD SOC whether STARS is within existing hunts/use cases, then cross-reference #3; record a distinct missing hunt only if found.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 41. SDLC Security Capabilities

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P1 | **Lead:** Dom/JP + STARS DevOps

**What the latest source actually says:** Implementation lists daily SonarQube, monthly Invicti UAT, and Tenable multiple times weekly in INTEG/UAT and weekly in Production.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented based on SDLC tooling.

**Assessment for final validation:** Clarify SonarQube=SAST, Invicti=DAST, Tenable generally infrastructure/vulnerability scanning (not SAST). Avoid unverified claims of every-build security gate.

**Exact next action and closure evidence:** Verify dated tool reports, current scope and pipeline gates. Data is useful even if a no-response annotation remains.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 42. Vulnerability Management

**Source:** Updated `Scanned Documents.pdf`, page(s) 13 | **Priority:** P0 | **Lead:** STARS vulnerability owner + SecEng/DBA/AHS

**What the latest source actually says:** Nov 6 Nessus summary: 1,191 findings (283 Critical, 717 High, 181 Medium, 10 Low). Invicti UAT reports zero for three named targets; SonarQube reports 7 vulnerabilities and 871 hotspots.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD says control tracks vulnerabilities/hotspots/weaknesses detected by enterprise tooling.

**Assessment for final validation:** High-severity count requires immediate prioritization, but totals alone are not proof of missed SLAs. Hotspots must be reviewed, not equated to confirmed vulnerabilities.

**Exact next action and closure evidence:** Export current findings by unique asset/CVE/plugin and age, reconcile duplicates and historical STIG scans, and assign owners/tickets/exception statuses; include next review date.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 43. Attribute Visibility/Analytics

**Source:** Updated `Scanned Documents.pdf`, page(s) 14 | **Priority:** P2 | **Lead:** ISD SOC analytics / Splunk

**What the latest source actually says:** Source notes STARS onboarded to Splunk and historical audit form; no distinct attribute analytics evidence shown.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD requests 2025 Auditable Events Form review again.

**Assessment for final validation:** If AEF is only missing item, do not mark separate partial; assess any distinct attribute signal analytics only if criteria require it.

**Exact next action and closure evidence:** Record actual analytics rule and field coverage or cross-reference #3, avoid duplicate 'gap'.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 44. Identity Risk Profile

**Source:** Updated `Scanned Documents.pdf`, page(s) 14 | **Priority:** P1 | **Lead:** OCIO ICAM/eAuth + identity assessor

**What the latest source actually says:** Source explicitly documents IAL2/AAL2 and a nonbadged contractor path using eAuth username/password single-factor.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented by OCIO ICAM/eAuth.

**Assessment for final validation:** Identity proofing/assurance is not identical to dynamic risk scoring; check whether exception/policy satisfies exact checklist requirement. Avoid automatic approval solely on 'ICAM'.

**Exact next action and closure evidence:** Use current OCIO risk policy/assurance owner, confirm contractor population and required control; document exceptions if material.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 45. Automated Access Revocation

**Source:** Updated `Scanned Documents.pdf`, page(s) 14 | **Priority:** P1 | **Lead:** OCIO ICAM + STARS app roles/DBA

**What the latest source actually says:** SSP elsewhere documents HR-triggered EAD account disablement but current end-user role/database revocation is not independently shown.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD proposes Fully Implemented because STARS uses OCIO ICAM/eAuth.

**Assessment for final validation:** An inherited disablement process can suffice for centralized accounts, but application role grants and SQL support identities must be understood.

**Exact next action and closure evidence:** Confirm authoritative termination workflow and app/SQL role cleanup with existing SOP/ticket evidence; no broad new app request.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 46. Database Backup

**Source:** Updated `Scanned Documents.pdf`, page(s) 14 | **Priority:** P1 | **Lead:** AVS backup/continuity + STARS SQL DBA

**What the latest source actually says:** The scanned ISD note says the app team considers the database-backup control N/A because STARS uses SQL Server via AVS; earlier contingency material includes RTO 96h/RPO 24h for several STARS functions.

**Initial ISD validation/reviewer note:** 2026-11-09: ISD records app team's N/A statement.

**Assessment for final validation:** A PaaS-specific geo-redundant database control may be N/A; **SQL Server backup/recovery is not N/A simply because it runs on AVS**.

**Exact next action and closure evidence:** Confirm exact requirement scope, AVS SQL backup owner, current backup schedule/retention and verified restore against applicable RTO/RPO. Document scoped N/A only.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 47. Log Alerts for Policy Changes

**Source:** Updated `Scanned Documents.pdf`, page(s) 14 | **Priority:** P1 | **Lead:** AHS/AVS config monitoring + ISD Splunk

**What the latest source actually says:** The validation note refers to Splunk and 2025 Auditable Events Form without identifying a separate policy-change alert rule.

**Initial ISD validation/reviewer note:** 2026-11-06: ISD repeats AEF review request.

**Assessment for final validation:** Per reviewer, do not duplicate #3 if no other gap. Yet policy-change alerts should be linked to actual detection coverage where required.

**Exact next action and closure evidence:** Verify applicable NSX/role/config change alert or inherited alerting control, then close or record a specific missing alert.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 48. Alert Email Address

**Source:** Updated `Scanned Documents.pdf`, page(s) 14 | **Priority:** P1 | **Lead:** ISD Splunk + STARS application contact owner

**What the latest source actually says:** Alert Email Address validation explicitly requests recipient POCs for STARS security alerts.

**Initial ISD validation/reviewer note:** 2026-11-09: App Team asked to update implementation text with security-alert recipient contacts.

**Assessment for final validation:** User confirms some requests were unanswered. This can be tracked as an unanswered request unless response evidence exists; not necessarily an absent alert system.

**Exact next action and closure evidence:** Check Splunk alert action/approved distribution list first; capture current recipients and ask responsible owner only to confirm accuracy. Record response status.

**Response handling:** If the original ISD note contains an Action Required, check the current Technical Party POC Updates (column K) for a dated answer. Per the user's handoff context, some application-team requests are unanswered. If this specific request was unanswered, record that as a process fact, then finalize based on the evidence that exists. Do not treat missing confirmation alone as a proven failure.

#### 49. Diagnostic Logs are not enabled

**Source:** Not separately identifiable in updated 14-page PDF | **Priority:** P2 | **Lead:** ISD reviewer / AVS platform

**What the latest source actually says:** The updated 14-page PDF does not separately display the historical 'Diagnostic Logs are not enabled' control.

**Initial ISD validation/reviewer note:** No November ISD note identified in this PDF.

**Assessment for final validation:** Do not import an October draft as if it appeared in the peer's new checklist. Ask whether this row was intentionally removed/merged.

**Exact next action and closure evidence:** If present in live workbook, distinguish Azure App Service diagnostics from VMware/guest diagnostic feeds; otherwise annotate 'not supplied' only.

**Response handling:** Do not recreate an absent row from the old draft as though it were in the current peer-reviewed scan. Ask the reviewer which live worksheet row, if any, contains this control.

#### 50. Other

**Source:** Not separately identifiable in updated 14-page PDF | **Priority:** P2 | **Lead:** ISD reviewer

**What the latest source actually says:** The historical 'Other' row is not separately visible in the new 14-page scan.

**Initial ISD validation/reviewer note:** No November ISD note identified in this PDF.

**Assessment for final validation:** Treat as not provided rather than assert No Additional Items.

**Exact next action and closure evidence:** Confirm whether live workbook retains this row and import actual text only if present.

**Response handling:** Do not recreate an absent row from the old draft as though it were in the current peer-reviewed scan. Ask the reviewer which live worksheet row, if any, contains this control.

## Priority-based transfer schedule

| Timing | Teammate deliverable | Definition of completion |
|---|---|---|
| **Handoff day: 2026-11-19** | Accept the authoritative updated PDF, this markdown, tracker, reviewer feedback and access-control evidence location | Teammate can identify all P0 issues, correct owners, prior completed work and limitations of screenshot/OCR evidence |
| **Next business day** | Verify Technical Party POC responses against all dated questions, assign P0 owners and retrieve current scans | Confirm which requests were actually unanswered; no generic second app questionnaire |
| **Coverage week 1** | MDE reconciliation, WAF/ModSecurity, TLS/Invicti matrix, SQL/Tenable issues, public exposure | Each P0 has a current artifact, named owner and decision or a specific blocker with escalation path |
| **Coverage week 2** | AVS inherited evidence, duplicate form request cleanup, status wording, exceptions and P1 controls | No duplicated form-only gaps, no ungrounded status changes, current owner artifacts linked |
| **Before final sign-off** | Reviewer-approved Final Validation Results and archive | Every control determined by verified application/inherited evidence; documented no-response facts; confirmed exception and POA&M references |

### Suggested reviewer-ready final validation wording

**A. Verified / closure with available evidence**

> **2026-11-19 ISD (DRAFT):** Reviewed [artifact and date], which documents [specific protection] for the applicable STARS/FNA AVS scope. No independent deficiency was identified for this control in the reviewed evidence. [If applicable: The application-team update requested on [date] was not provided during the annual review round.]

**B. Inherited AHS/AVS infrastructure control**

> **2026-11-19 ISD (DRAFT):** The applicable [network/firewall/platform logging/platform hardening] function is implemented by the FNA AVS shared infrastructure owner (AHS). Current inheritance and applicability to STARS were [verified by source / requested and not confirmed]. STARS application personnel are not the principal implementing owner.

**C. Application team provided no response**

> **2026-11-19 ISD (DRAFT):** The application team did not provide a documented response to ISD's [date] validation request during the available annual-update round. ISD assessed [existing evidence] and determined [supported outcome]. [Only include a gap where a particular requirement is demonstrably absent.]

**D. Confirmed implementation gap, not mere missing paperwork**

> **2026-11-19 ISD (DRAFT):** [Report/source and date] identifies [exact unmet requirement] affecting [defined STARS component]. The issue is tracked under [approved internal ticket/POA&M], with remediation or exception owned by [named control owner].

**E. AEF cross-reference without duplicative Partial assessments**

> **2026-11-19 ISD (DRAFT):** STARS's 2025 Auditable Events Form review is tracked under control #3. This outstanding document review does not establish a second, independent deficiency for this control. Any separately verified missing logging source is tracked distinctly.

**F. No response but existing tool evidence sufficient**

> **2026-11-19 ISD (DRAFT):** Although the application team did not provide an additional response to [dated request], existing [ISD Splunk/Tenable/Invicti/SonarQube/ICAM/AHS] evidence supports [bounded conclusion]. No broader implementation gap is asserted from the lack of a reply alone.

**G. Correct future tense**

> Replace "This item will be marked Fully Implemented" with "ISD reviewed [evidence] and determined the control is implemented for [scope]" **only when the review has actually happened and the reviewer approves**.

## Resource Graph and non-Azure verification

**Resource Graph is useful for authorized Azure-visible underlay and shared network inventory, not an authoritative substitute for vCenter, Apache ModSecurity, VMware NSX, Tenable, Microsoft Defender, SQL Server or FNA Splunk.** Use the [eight read-only queries in the companion playbook](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_avs_read_only_resource_graph_playbook_2026-11-19.md).

Suggested starting query, in Azure Portal > Resource Graph Explorer after verifying the correct tenant and selected subscriptions:

```kusto
ResourceContainers
| where type =~ "microsoft.resources/subscriptions"
| project subscriptionName = name, subscriptionId,
          subscriptionState = tostring(properties.state)
| order by subscriptionName asc
```

Then:

```kusto
Resources
| where type in~ (
    "microsoft.avs/privateclouds",
    "microsoft.hybridcompute/machines",
    "microsoft.connectedvmwarevsphere/virtualmachines",
    "microsoft.network/applicationgateways",
    "microsoft.network/applicationgatewaywebapplicationfirewallpolicies",
    "microsoft.cdn/profiles"
)
| summarize resourceCount = count() by subscriptionId, type
| order by subscriptionId asc, type asc
```

**Read permission interpretation:** If STARS is not present, first verify RBAC/subscription scope and whether guests are Arc-enabled; do **not** conclude STARS assets or WAF controls are absent. Apache ModSecurity is configured inside a web-server deployment, so a query showing no Azure WAF is not a WAF finding.

### Trusted outside references checked during this review

- [NIST SP 800-52 Rev. 2, TLS support guidance](https://csrc.nist.gov/pubs/sp/800/52/r2/final): TLS 1.3 support requirement and continued supported TLS 1.2.
- [Microsoft Schannel TLS protocol version support](https://learn.microsoft.com/en-us/windows/win32/secauthn/protocols-in-tls-ssl--schannel-ssp-): Windows Server 2016/2019 native Schannel versus 2022+.
- [ModSecurity official `SecRuleEngine` documentation](https://modsecurity.org/docs/3-reference-manual/3-2-configuration-directives/): On/DetectionOnly/Off and the need for effective rules.
- [Microsoft Defender for Endpoint device inventory](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview): Active sensor and onboarding status are separate from a tool listed as deployed.
- [SonarQube security hotspot rules](https://docs.sonarsource.com/sonarqube-cloud/standards/managing-rules/rules): Security hotspots need review before classification as vulnerabilities.
- [AVS and Defender for Cloud integration](https://learn.microsoft.com/en-us/azure/azure-vmware/azure-security-integration): Guest security and Arc integration are separate from AVS private-cloud existence.
- [Azure Resource Graph permissions](https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview): Only accessible scopes are queryable.
- [AVS management/shared responsibility](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/azure-vmware/eslz-management-and-monitoring): platform versus guest application controls.

## Transfer checklist

- [ ] Current Excel and Technical Party POC Updates column K location supplied to teammate
- [ ] Updated Nov 19 `Scanned Documents.pdf` shared through an approved internal file location
- [ ] November 10 reviewer feedback retained
- [ ] This GitHub handoff and CSV tracker reviewed by receiving teammate
- [ ] P0 owners and deadlines accepted (Dom/JP; AHS/AVS; UV; ISD Splunk; SQL DBA; Tenable)
- [ ] Current Nessus/Invicti/SonarQube evidence accessible without putting sensitive exports in GitHub
- [ ] Current 2025 Auditable Events Form response status checked and tracked only once
- [ ] Finalization terms and no-second-broad-round rule understood
- [ ] Any historical source differences, including the three controls not located, resolved against live workbook
- [ ] Reviewer approves any actual changes to Final Validation Results

**Source caveat:** Exact wording from scanned documents can be affected by image resolution/OCR. This handoff paraphrases evidence and uses stable short phrases. Final validation quotations should be checked against the source page image before copying into a signed record. Internal host/IP details and security report exports belong in controlled storage, not the GitHub repo.
