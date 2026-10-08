# DG Security Impact Analysis: Joe Review Preparation

**Change request:** CR202609301653  
**Application:** Dietary Guidelines (DG) public website  
**Recommendation in finalized SIA:** Conditionally Approve  
**Meeting format:** 30 minutes for four SIAs total; target **5 minutes to present DG**, reserving 1-2 minutes for questions  
**Evidence:** Finalized four-page DG SIA screenshots, October 7 application-team emails, and Invicti/SonarQube screenshots discussed during preparation  
**Prepared:** October 8, 2026

> **Purpose:** A speaking guide and technical Q&A, not a replacement for the signed SIA. Distinguish verified findings, application-team statements, and unverified remediation. Do not imply an exception was approved merely because approval is recommended.

## 1. Five-minute speaking script

### 0:00-0:45: What is changing?

"For DG, CR202609301653 migrates the public Dietary Guidelines website from its current Azure Web Apps hosting, FNS0206, to the Azure KWAPS environment, FNS1801. The primary changes involve hosting and the public traffic path, particularly changing the www.dietaryguidelines.gov CNAME from the existing Akamai route to Azure Front Door. The originally planned implementation date was October 14."

### 0:45-1:30: Security impact and unusual change timeline

"ISD identified an actual availability impact associated with the change. On October 7, DG monitoring received repeated HTTP 404 responses. The application team reported that Lumen implemented the CNAME change ahead of schedule, which resulted in an outage. They therefore proceeded with the KWAPS switchover earlier than planned, before completion of CCB approval. We documented this sequence rather than treating October 7 as the original planned date. We also confirmed with the application team that DG logs were being sent to Splunk."

### 1:30-3:40: Vulnerability findings and context

"The SIA includes findings from multiple tools, each looking at a different aspect of security.

For Tenable Nessus, we identified 50 KWAPS infrastructure findings, 25 Critical and 25 High. Thirty are past the permitted remediation timeframe. Riley explained that 28 of those overdue OpenSSL-related findings are expected to be addressed by an updated Tanium version pending CEC approval, while two require Microsoft patches. Those are planned dependencies, not verified fixes.

For Invicti, six web application findings were identified in DG UAT, four Medium and two Low. Examples include insecure HTTP use, HSTS configuration issues, weak ciphers, possible BREACH exposure, a missing X-Content-Type-Options header, and possible backup-file disclosure.

For SonarQube, DG onboarding was reported, but I couldn't positively identify DG-specific results. I did not assign another application's findings to DG.

Defender for Cloud identified 73 cloud security configuration findings in the assessed environment, and its container scanning reported 318 vulnerability occurrences across two registries. Riley stated that many container findings relate to SOLR 9.10.1, with approval being pursued for SOLR 10.0.0. Some images may be older, nondeployed images retained in the registries."

### 3:40-4:45: Recommendation and conditions

"ISD recommended conditional approval because the findings remain outstanding and require tracking and remediation. The conditions require a separate approved change request before decommissioning legacy resources after migration, prioritization of overdue vulnerabilities based on risk and severity, and remediation within USDA DR 3530-006 timelines. The SIA specifies Critical findings within 14 days, and High, Medium and Low within 30 days.

We are not treating these findings as remediated, or the early CNAME change as retroactively approved, simply because we recommend conditional approval."

### 4:45-5:00: Close

"The main risks are the demonstrated availability disruption, existing infrastructure and application findings, and unverified closure of planned remediations. My recommendation is conditional, with continued remediation accountability and change-management oversight."

---

## 2. Final SIA: what each section actually means

### Change description

- Existing hosting: Azure Web Apps, FNS0206.
- Target hosting: Azure KWAPS, FNS1801.
- Public DNS/routing: the CNAME for www.dietaryguidelines.gov switches away from the prior Akamai path toward Azure Front Door.
- A redirect from the bare/non-www domain to www was being reviewed, not conclusively specified as implemented.
- Planned cutover: October 14, 2026.
- Reported expedited cutover: October 7 after an early third-party DNS change.
- The migration is chiefly a **hosting, DNS and routing change**, not evidence of a wholesale codebase rewrite.

**Why this matters:** Hosting changes can affect availability, TLS termination, WAF coverage, origin access, logging, and baseline configuration even when the application's business functions remain similar.

### ISD Analysis and Security Observations

- The confirmed issue connected to the proposed change is **availability**: monitoring recorded failed HTTP checks returning 404, and the application team confirmed an outage.
- A 404 is an HTTP response indicating that the requested resource was not found. It is not, by itself, a DNS-resolution failure. The specific component that returned the 404 has not been established in the material reviewed.
- The premature CNAME change was attributed to Lumen in the team's email. The application team reported proceeding with the KWAPS switchover prior to CCB approval in order to restore service.
- The emails reviewed did **not** provide a final recovery timestamp or independent post-cutover validation. Do not say these have been verified unless new evidence is supplied.
- The application team confirmed DG log ingestion into Splunk. This establishes reported visibility but not complete post-migration log coverage.

**Do not conflate:** Existing vulnerability scan findings are not all necessarily **caused by** this migration.

### Tenable Nessus: infrastructure/network scanning

The finalized SIA reports **50 vulnerabilities**, consisting of **25 Critical** and **25 High**:
- **Outside the permitted remediation timeframe:** 30, made up of **25 Critical** and **5 High**, associated with KWAPS platform assets.
- **Within the permitted remediation timeframe:** 20 High.
- The listed OpenSSL entries are multiple vulnerability-check occurrences across affected systems, not automatically 50 distinct CVEs.
- Riley's October 7 explanation: the 30 overdue findings are not directly actionable by the application team; an updated Tanium version pending **CEC approval** is expected to address 28, and two require Microsoft-supplied patches.
- **Important distinction:** This is the application's explanation for remediation dependencies. It is **not proof** the platform owner has fixed, formally accepted, or waived any finding.

**Why include them?** The website is moving onto a shared platform; its baseline and host-level vulnerabilities materially affect security of the target hosting environment.

### Invicti: dynamic web application scanning

The SIA summarizes **six DG UAT findings: four Medium and two Low**.

| Finding | Severity | Why Joe should care |
|---|---|---|
| Insecure HTTP Usage | Medium | Requests over HTTP can lack transport encryption; a forced HTTPS redirect should be verified. |
| HTTP Strict Transport Security (HSTS) Errors and Warnings | Medium | Browser HTTPS-enforcement policy has configuration issues; validate the header and the actual HTTPS redirect behavior. |
| Weak Ciphers Enabled | Medium | Weak TLS options can reduce confidentiality/integrity of transport security. |
| [Possible] BREACH Attack Detected | Medium | Response compression plus reflected secrets can permit side-channel inference in certain conditions; verify the actual exposure. |
| Missing X-Content-Type-Options Header | Low | Missing nosniff protection may permit content-type misinterpretation in some browsers/scenarios. |
| [Possible] Backup File Disclosure | Low | An apparent backup file such as /core/install.php_old could expose old code or sensitive information if accessible. Validate the file response. |

**Why not overstate this?** These are scan findings on **UAT**. The SIA alone does not prove every finding is present on the newly cut-over production site.

**Document cleanup:** The finalized SIA's overall Invicti total is six; a subsection that says "1 Vulnerability" before listing all six should be corrected for consistency.

### SonarQube: source-code scanning

- DG was reported as onboarded, but **the DG-specific SonarQube project/results could not be confidently mapped**.
- A separate screenshot showing 71 SonarQube vulnerabilities concerns KWAPS-MyPlate components, **not verified as DG**.
- Therefore, the correct DG statement is: **scan attribution unverified**, rather than "0 vulnerabilities" or any borrowed count.
- If asked, explain that SonarQube performs source-code analysis; the absent app mapping is a visibility gap, not evidence the code is clean.

### Microsoft Defender for Cloud: configuration posture

The SIA records **73 configuration/security findings: 17 High, 24 Medium and 32 Low** across the assessed KWAPS/cloud resources.

Examples appearing in the SIA include:
- Kubernetes cluster recommendations such as disabling automounting API credentials.
- Container images and image vulnerability assessment.
- Azure resource networking, permissions, or access restrictions.
- Storage access controls and infrastructure/VM hardening.
- Activity-log alerts for security operations and NSG/SQL firewall-rule changes.

**Scope caveat:** These are findings across resources assessed for DG/KWAPS. The SIA does not establish that all 73 are separate vulnerabilities in DG application code, nor that every resource belongs exclusively to DG.

Riley said the team is tracking these items, with remediation expected to begin in early November 2026; some work requires coordination with the infrastructure specialist who is temporarily off-project.

### Container vulnerability findings

The SIA reports **318 vulnerability occurrences** across two DG container registries, **159 occurrences per registry**:
- 40 Critical
- 108 High
- 126 Medium
- 44 Low

**Interpretation:**
- These are **occurrences in scanned images**; they are not necessarily 318 different CVEs or 318 running containers.
- A vulnerable software package can occur in several image versions and multiple registries.
- Riley explained many findings relate to **SOLR 9.10.1** and that approval is being pursued for **SOLR 10.0.0**.
- The team also identified potentially obsolete images retained in the registry. Those should be verified as nondeployed before cleanup, and any decommissioning should follow applicable change control.

**Do not say:** SOLR 10 is already deployed, all issues will be fixed by upgrading, or the images are confirmed unused. Those claims were not established in the reviewed evidence.

### Detailed ISD Recommendation

The finalized SIA is **Conditionally Approve**. Its conditions are:

1. **Separate CR for decommissioning:** The application team must submit a separate change request for approval before removing legacy resources or services after the migration.
2. **Prioritize overdue findings:** Remediation of past-due vulnerabilities must be prioritized according to risk and severity.
3. **Comply with USDA DR 3530-006:** Remediate vulnerabilities within prescribed timeframes.
4. **Maintain timely remediation:** The document calls out 14 days for Critical, 30 days for High/Medium/Low findings.

The last two overlap conceptually; present them jointly as the requirement to meet the cited remediation policy. If pressed, point to the regulation and current agency exception procedures rather than assuming an overdue finding is automatically authorized.

**Conditional approval does not erase:** the earlier CNAME change without prior CCB approval, the production outage, overdue findings, or a need for risk acceptance where applicable.

### Risk Management Summary (page 4)

| Question | Answer in SIA | Explain it this way |
|---|---|---|
| Lead aware of security issues? | Yes | The team discussed vulnerabilities, hosting changes and remediation constraints. |
| Components/software scanned? | Yes | Nessus, Invicti and Defender have findings; SonarQube-specific mapping remains unresolved. |
| Known vulnerabilities? | Yes | Documented across network, web, configuration and container scanning. |
| Privacy / PII concerns? | No | The reviewed change did not identify new PII-specific issues; this is not a blanket privacy guarantee. |
| Records management concerns? | No | The provided scope did not identify a new records-management issue; decommissioning still needs separate review. |

### Impacted NIST SP 800-53 Controls (page 4)

- **CM-2: Baseline Configuration.** A hosting change requires ensuring that the target environment matches an approved secure configuration baseline.
- **RA-5: Vulnerability Monitoring and Scanning.** Tools identify findings, but there must also be ownership, prioritization, remediation and verification.
- Related concepts Joe might ask about: **CM-3** (Configuration Change Control), **SI-2** (Flaw Remediation), **AU** controls (logging and audit), and **SC** controls (communications/network protections). These are supporting conceptual mappings, **not extra controls listed in the finalized SIA**.

---

## 3. Evidence timeline and how to cite it verbally

| Date | Evidence | Safe conclusion |
|---|---|---|
| Sept. 22 | Invicti last-seen results in reviewed DG screenshots | Six UAT findings appear; status reflects those scan dates. |
| Oct. 5 | Nessus and Defender scan results cited in SIA | Findings remain reported in the SIA; don't assume later remediation. |
| Oct. 7 | Automated DG website monitoring alert | Five of five HTTP checks failed, last response code 404. |
| Oct. 7 | Team email about DG outage | Lumen changed CNAME earlier than requested; team confirmed outage and proceeded with accelerated KWAPS switchover. |
| Oct. 7 | Riley Toombs response | Tanium/OpenSSL explanation, dependency on Microsoft patching, Defender tracking, and planned SOLR upgrade. |
| Oct. 14 | Original planned implementation date | Retain as originally planned cutover date, not proof that early cutover was approved. |

---

## 4. Technical questions Joe might ask

### Fundamental security concepts

**What is the CIA triad?** Confidentiality (prevent unauthorized disclosure), Integrity (prevent unauthorized alteration), and Availability (keep systems/services accessible). The observed DG outage primarily affects Availability.

**What are CISA's five Zero Trust pillars?** Identity, Devices, Networks, Applications and Workloads, and Data. Cross-cutting capabilities include visibility/analytics, automation/orchestration, and governance.

**What is Zero Trust?** Do not assume implicit trust from network location; continually evaluate identity, device, access scope and context, and enforce least privilege.

**SAST versus DAST?** SAST analyzes source or compiled artifacts for security patterns, while DAST sends requests to an operating application and evaluates responses. SonarQube is primarily SAST; Invicti is DAST.

**Nessus versus Defender for Cloud?** Nessus detects network/host vulnerabilities and configurations. Defender for Cloud aggregates Azure posture findings and vulnerability assessments, including cloud configurations and container images.

**What is a CVE?** A standardized identifier for a publicly disclosed vulnerability. One CVE can be detected repeatedly across hosts or images. Conversely, not every scanner recommendation is a CVE.

**What is a waiver or risk acceptance?** A formal mechanism to handle unresolved risk subject to approvals, scope, expiry, and compensating controls. It does **not** remediate the vulnerability.

### DNS, networking, migration

**What is DNS?** The application-layer naming system for discovering how to reach hosts/services.

**What is a CNAME?** A DNS alias: one hostname points to another hostname rather than directly to an IP address.

**What is the difference between DNS and HTTP?** DNS resolves how to reach a service; HTTP conveys application requests and responses after a connection is established.

**What is a 404?** HTTP Not Found. A responding endpoint could not find the requested resource. It does not independently prove DNS failed.

**What ports are common?** HTTP: TCP 80. HTTPS: TCP 443. DNS: UDP 53 commonly and TCP 53 for some uses. TLS protects HTTPS application traffic.

**Why can switching a CNAME early break the website?** Traffic may reach a new frontend or origin before custom-domain binding, certificates, routes, health checks or application deployment are ready.

**What is Azure Front Door?** An edge application-delivery and routing service. Depending on configuration, it can terminate TLS and apply WAF policies, cache traffic and route requests to origins.

**Does Azure Front Door imply that WAF is enabled?** No. Confirm the actual associated WAF policy and mode before claiming it is enforced.

**Why is origin restriction relevant?** If users can reach the backend origin directly, they may bypass security controls applied at the frontend.

**What's a TLS handshake?** Negotiation and authentication steps that establish encrypted transport, typically using a server certificate and agreed cryptographic keys.

**What's HSTS?** An HTTP security policy telling browsers to use HTTPS for a hostname; it complements, but does not replace, correct HTTPS routing.

**Why does a redirect matter?** A server-side HTTP-to-HTTPS redirect moves requests to encrypted transport. HSTS adds browser-side enforcement for subsequent visits, subject to HSTS behavior and configuration.

### Vulnerability and platform challenges

**Why so many Critical Nessus findings?** The findings count detections across hosts/checks. Identify distinct affected assets and CVEs before equating the count to unique exploitable flaws.

**Why conditionally approve with Critical findings?** A remediation plan is reported, but not yet verified. Conditional approval means remediation obligations remain; any required acceptance of overdue Critical risk must be decided under the agency's established process. If Joe judges the risk unacceptable, an approval hold may be appropriate.

**Who fixes Tanium/OpenSSL versus application code?** Platform ownership and software supply-chain responsibilities differ. Riley states the application team cannot directly patch certain bastion-host components; work must be coordinated with platform owners and vendors.

**What is SOLR?** Apache Solr, an open-source search platform. Its version in container images can introduce package/component vulnerabilities that require upgrading and verification.

**Why scan unused images?** Registries retain older image versions, and vulnerability tools assess them even if no running deployment references them. Verify use before deletion; reconcile registries and active deployments.

**Why not report the 71 SonarQube vulnerabilities?** The available SonarQube screenshot maps to MyPlate-related projects, not a verified DG application project. Misattribution is less defensible than acknowledging the coverage gap.

**Why are Defender recommendations not all CVEs?** A configuration recommendation can identify weaknesses such as broadly scoped permissions or missing network restrictions without referencing any specific vulnerable package.

**Why separate decommissioning change control?** Removing legacy resources affects rollback, dependencies, asset inventory, possible data/record retention, routing, and business continuity. The migration CR does not automatically authorize decommissioning.

**Can the current SIA retroactively approve Lumen's early change?** No. It can document the event and assess security impact, but the approval process or incident process must separately address the prior deviation.

---

## 5. Questions to anticipate from Joe specifically

**"What security impact was actually introduced?"**  
"The observed availability impact associated with the premature CNAME change and resulting outage. Most of the scan findings concern existing or target-environment security posture rather than a demonstrated new flaw created by changing the DNS record."

**"If logging is working, are you done?"**  
"No. We have the application's confirmation that logs are reaching Splunk; full post-cutover source coverage, alerting and retention should still be verified."

**"Who said these vulnerabilities are being fixed?"**  
"Riley Toombs provided the application-team update on October 7: pending CEC approval for a Tanium update, Microsoft patches for two findings, tracking of Defender findings, and a proposed SOLR 10.0.0 upgrade. These are current plans, not confirmed closures."

**"What happens if 14 days pass and Critical vulnerabilities remain?"**  
"They require escalation and handling under the applicable vulnerability and exception processes. A recommendation to conditionally approve does not waive those requirements."

**"Were the six Invicti findings on production?"**  
"The SIA's detailed six findings are from DG UAT. I would not represent them as confirmed production vulnerabilities without production-specific validation."

**"Why didn't you list SonarQube vulnerabilities?"**  
"We could confirm onboarding, not which SonarQube projects map to DG. We kept the coverage gap explicit instead of borrowing MyPlate scan results."

**"Did the October 7 action restore the website?"**  
"The email confirms the team intended to complete an expedited KWAPS switchover to restore it. The materials reviewed do not independently establish final restoration time or a passing follow-up health check."

**"Why do you have both CM-2 and RA-5?"**  
"CM-2 addresses the secure configuration baseline of the new hosting environment. RA-5 addresses identification and management of vulnerabilities on that environment."

---

## 6. Final review checklist

- [ ] Confirm whether DG was restored, with the actual time and validation evidence if available.
- [ ] Ensure the SIA's Invicti "1 Vulnerability" subsection heading is corrected if the detailed list contains six findings.
- [ ] Confirm whether any newer Nessus/Defender scans supersede the documented findings.
- [ ] Don't imply the Tanium, Microsoft, SOLR or Defender remediation has already happened.
- [ ] Don't use SonarQube MyPlate findings for DG.
- [ ] Differentiate registry vulnerability occurrences from running-container exposure.
- [ ] Know the distinction between the original October 14 schedule and October 7 early change.
- [ ] Review exactly what the conditions authorize and what remains an unresolved risk.
- [ ] Keep the spoken presentation to approximately five minutes and use this document to answer questions.

**One-line summary to remember:** "DG is an Azure hosting and DNS migration with a documented availability incident and existing platform, web and container findings; ISD recommends conditional approval subject to remediation and separate change control for legacy decommissioning."
