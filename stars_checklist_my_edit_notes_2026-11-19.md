# My STARS Checklist Edit Notes

**Working notes for final validation | November 19, 2026**  
**Source I'm working from:** The updated 14-page `Scanned Documents.pdf` that was sent for Michael's review, **not** the older October screenshot draft.  
**Reviewer feedback:** Michael's November 10 Teams message.  
**Current hosting:** STARS is on **FNA Azure VMware Solution (AVS)**, not the old DISC hosting environment.

> These are **my notes on what I would edit, verify, or add to the checklist**, not a replacement assessment. I want the next person to be able to make the actual edits in the working Excel file. The PDF is a snapshot of the reviewed checklist. I have not independently logged into AVS, Tenable, Tanium, Splunk, MDE, Invicti or SonarQube to confirm the current settings. Some application-team questions were not answered in the annual round, so I need to capture those as unanswered where applicable, without automatically calling the underlying controls noncompliant.

## How I want to handle the final edits

- [ ] **Work directly from the latest Excel checklist.** The PDF is the current reviewed snapshot, but I need to confirm any cells that changed after it was generated. Michael specifically wants a **spelling/grammar pass on column J**, which contains the ISD validation wording in this version.
- [ ] **Keep the application team's descriptions separate from ISD's conclusions.** If their implementation description is outdated or discusses the wrong control, I should note the required correction and whether they responded. I should not silently rewrite it as if the application team made that claim.
- [ ] **Do not send another full annual questionnaire.** The application team had one response opportunity. Where they did not reply, I should record that fact against the *specific prior request* and make the best supported final determination using existing documents and security-tool evidence.
- [ ] **Do not label a pending confirmation a gap by itself.** A gap needs a specific missing required security control, unmet requirement or validated finding. An unanswered question is a process/evidence limitation.
- [ ] **Do not repeat the Auditable Events Form issue everywhere.** The form was completed in **2025** according to the *current* PDF. I should track the outstanding review under **#3 Auditable Events Form**; in logging, SIEM, threat hunting and analytics, just reference #3 if that is the only outstanding issue.
- [ ] **Move AVS infrastructure responsibilities to the right owner.** Michael identified **Cloud Platform Hardening (#12), Firewall/IDS/IPS (#14), Platform Audit Logging (#18), and Cloud Platform Security Scanning (#29)** as **AHS/FNA AVS inherited controls**, not primarily STARS application-team controls.
- [ ] **Fix future tense after actually validating.** Replace `This item will be marked fully implemented` with a factual completed-validation statement only when the cited evidence supports it. Otherwise say what I reviewed and what remains unresolved.
- [ ] **Update AppSec POCs.** For **Invicti and SonarQube**, **Dom is primary and JP secondary**. This should also be reflected in the POCs/contact section.

### My standard wording if the app team did not respond

Use only after checking the actual **Technical Party POC Updates** column for the control:

> **ISD final validation (draft):** No application-team response was provided to ISD's [original date] request during the annual review. I reviewed the existing [specific SSP/SOP/tool evidence] and [supported conclusion]. [Only state an implementation gap if the evidence establishes what is missing.]

If the answer is already supported internally, I should write the verified control evidence and add the no-response fact only if useful. I **should not** leave the entire control open merely because someone did not answer a redundant question.

## What I need to work on first

| Priority | Controls | Edit/validation I need to complete | Best source or person |
|---|---|---|---|
| **P0** | #42, #11 | Triage actual current **Nessus/SQL/STIG** findings, assign owners, record remediation or exceptions. | Tenable, Tanium, DBAs, SecEng |
| **P0** | #15 | Change the WAF analysis to **Apache ModSecurity**, not just Cisco ASA; confirm effective enforcement and coverage. | STARS Apache owner; Dom/JP as needed |
| **P0** | #8 | Check **TLS 1.3** through Invicti by actual endpoint, including older Windows web-server constraints. | Invicti / Dom / JP / Apache team |
| **P0** | #22 | Reconcile **every STARS Windows VM** with Microsoft Defender for Endpoint. | UV/SecEng, MDE, AVS VM inventory |
| **P0** | #24 | Use **SQL Server 2022** findings and Tenable/Tanium for the database-specific final note. | Tenable, Tanium, SQL DBA |
| **P0** | #25 | Review which assets are public in Tenable; document business-approved exposure and any unexpected exposure. | Tenable + current network diagram |
| **P0** | #3 | Verify whether the app team reviewed the **2025** Auditable Events Form and avoid repeating this issue elsewhere. | ISD Splunk and app-team reply column |
| **P1** | #12, #14, #18, #29 | Correct ownership and reference **AHS/FNA AVS** inherited implementation. | AHS / AVS shared-control evidence |
| **P1** | #23, #28, #35, #38 | Resolve Storage N/A scope, container contradiction, password future tense and device-posture inheritance. | AVS/app team; ICAM; UV/Jonathan |

## Specific edits and notes, control by control

These numbers match the historical 50-control review order. **Three controls (#21, #49, #50) could not be separately identified in the new PDF**, so I need to reconcile those against the live workbook rather than inventing a new validation entry. PDF page references are to the **new 14-page scan**.

### 1. Complete Inventory (PDF p. 1)
- **What I already have:** The updated description says STARS is in Azure AVS; the SSP/Contingency Plan identify components, and a software spreadsheet is referenced in another column. The November 9 ISD note asks infrastructure to review the attached inventory.
- **My edit:** Keep the existing inventory request. The application narrative is not itself a full current guest VM/software inventory. I should document that the **current FNA AVS VM list, SQL servers, applications and responsible owners** need to match the inventory. Check whether infrastructure responded before writing a new question.
- **Close with:** Reviewed inventory or a specific list of missing/outdated assets, not just a statement that STARS is in AVS.

### 2. Network Architecture (PDF p. 1)
- **What I already have:** The October 27 ISD note requests review of the network architecture diagram in Additional Evidence.
- **My edit:** Update any old **DISC** architecture references to the current **FNA AVS** environment, once AHS confirms the actual diagram. Make sure STARS, OSA, ORA, DMZ/NSX, firewalls, public ingress and internal database tiers are represented. Check whether the requested review was answered.
- **Owner:** AHS/FNA AVS networking, with application-team input on the application flows.

### 3. Auditable Events Form (PDF pp. 1-6)
- **Correction I need to make:** Use **2025**, **not 2023**, as the year of the Auditable Events Form in the latest ISD note.
- **What I already have:** The AU SOP Appendix A contains the event matrix. The scan also documents some events as Not Implemented/Not Applicable, local SQL/Common DB events, and Apache/server events that do not all go to Splunk.
- **My edit:** Keep the October 27 Action Required request here, check for a response, and track the 2025 form review **once** under this control. I should distinguish **form acknowledgment** from any independently confirmed missing log feed.
- **Copy-ready cross-reference for other controls:** `The outstanding review of the 2025 STARS Auditable Events Form is tracked under Auditable Events Form (#3). No separate control deficiency is being asserted solely because that review remains open.`

### 4. Data Flow Diagrams (PDF p. 6)
- **What I already have:** SSP Section 9 describes STARS diagrams and OSA/ORA data flows; ISD requested application-team review October 27.
- **My edit:** Note whether those diagrams describe **current AVS routes** instead of relying on historical architecture. If the application team did not respond, record that; do not claim the system lacks a DFD when the SSP clearly contains one.

### 5. Network Segmentation (PDF pp. 6-7)
- **Main correction:** The description points to DISC-managed segmentation, but STARS now runs on **FNA AVS**.
- **My edit:** Route current NSX segmentation, DMZ, internal/external zones and inherited network-control evidence to **AHS/AVS**. Retain the old request as unanswered if necessary, but do not make the app team the infrastructure implementer.

### 6. Use of GFE for Application Development (PDF p. 7)
- **What I already have:** October 27 question about whether GFE is used for STARS development/maintenance.
- **My edit:** Check the organization's device policy or existing approved exception. If no app response was provided, record that rather than asserting non-GFE use. Close if the enterprise policy/evidence is already adequate.

### 7. Change Control Board (PDF p. 7)
- **What I already have:** The October 27 note identifies approved STARS CCB change **CR#202610151601**, dated **October 22, 2026**.
- **Grammar edit:** Change `This item will be marked fully implemented` to a completed observation **only after confirming the CR approval**.
- **Suggested wording:** `ISD reviewed the STARS change-control documentation, including CR#202610151601, approved on October 22, 2026. This supports implementation of the documented CCB review process.`
- **No new app-team question needed** unless the CR cannot be verified or a relevant environment is out of scope.

### 8. Encryption in Transit (PDF p. 7)
- **Reviewer correction:** The checklist should not treat a stated TLS 1.2 minimum as proof that TLS 1.3 is disabled. Michael specifically asked me to **use Invicti TLS results** and identify any Windows Server 2016/2019 web servers.
- **My edit:** Build a short endpoint matrix for STARS/OSA/ORA: endpoint, scan date, negotiated TLS version, actual TLS terminator (Apache/edge/Windows) and any exceptions. A frontend TLS 1.3 result does not automatically establish TLS 1.3 on backend connections.
- **Suggested validation note:** `ISD reviewed the available TLS configuration statements, which specify TLS 1.2 or higher for the STARS web tier. Current negotiated TLS versions will be validated using Invicti results for each applicable web endpoint. Any unverified endpoint or version-specific limitation will remain open with a defined owner.`
- **Leave open only for:** A specific required TLS capability or endpoint that is unsupported or not evidenced. Do not imply that using TLS 1.2 is automatically a failed connection.

### 9. Encryption at Rest (PDF p. 7)
- **What I already have:** Field-level PII encryption is described for SSN/DOB, while the implementation says VM-level encryption was not enforced and the team was exploring it.
- **My edit:** Reconcile that statement with the **current AVS storage/vSAN configuration**. Separate vSAN datastore encryption, guest/VM encryption, SQL Server TDE, field encryption and encrypted backups rather than declaring all data unencrypted or fully protected.
- **App-team response:** A timeframe was requested October 27. If there is no reply, note that fact and use AHS/DBA evidence for the actual remaining scope.

### 10. PKI Management (PDF pp. 7-8)
- **What I already have:** The October 27 request asks whether sensitive data uses USDA-managed customer-managed keys (CMKs).
- **My edit:** Clarify **which encryption layer** the CMK requirement applies to. AVS storage service keys, SQL TDE certificates and application encryption can have different ownership. The current SSP excerpt on this row includes unrelated development-tool text, so it is not enough by itself.
- **If unanswered:** Record no response to the original CMK request. Do not claim every encrypted resource lacks a CMK unless we actually verify key management.

### 11. VM/Server Hardening (PDF p. 8)
- **What I already have:** July 23, 2026 STIG/compliance findings and a November 9 ISD follow-up about outstanding findings.
- **My edit:** I need the actual **current finding status**, not another general explanation of hardening. Use **Tenable and Tanium** to identify current AVS Windows/Linux/SQL hosts, patch state, STIG applicability, remediations and approved exceptions.
- **Important:** The July compliance snapshot and November Nessus findings are **different reports**. Do not add their counts together or call every historical finding still open.
- **Suggested validation:** `ISD reviewed available STIG and vulnerability scan results for STARS guest servers. Applicable findings require reconciliation against current Tenable/Tanium status, remediation records and approved risk exceptions. The final disposition will identify any confirmed overdue or unmitigated control findings.`

### 12. Cloud Platform Hardening (PDF p. 8)
- **Reviewer correction:** **Inherited from AHS/FNA AVS**, not primarily implemented by STARS developers.
- **My edit:** Remove/replace wording that asks the app team to personally implement `CIS 1.3.0` or `ASC Default` without checking applicability. I should verify the current benchmark/version with **AHS/AVS** and document the inherited control boundary.
- **Suggested replacement:** `STARS is hosted on FNA AVS. The applicable cloud-platform hardening controls are managed by the AVS shared infrastructure owner (AHS). ISD will reference the inherited control implementation and applicable hardening evidence for STARS; any guest-OS or application-specific requirements are assessed separately.`

### 13. Cloud Service Offerings (PDF pp. 8-9)
- **What I already have:** October 28 question asking whether STARS uses other cloud offerings besides Azure.
- **My edit:** Check the approved service/application inventory first. If unanswered, document the nonresponse; do not imply unauthorized services exist. The implementation description should identify current FNA AVS services rather than only historical DISC/CEC material.

### 14. Firewall/IDS/IPS (PDF p. 9)
- **Reviewer correction:** **AHS/FNA AVS inherited control**. The current implementation text describes DISC-era firewalls/IDS and historical Cisco ASA boundaries.
- **My edit:** Document the current AVS perimeter, NSX/firewall/IDS protection and shared-service owner. Do not simply repeat the older question asking the app team whether STARS moved to AVS.
- **Suggested replacement:** `STARS uses FNA AVS shared infrastructure for applicable network firewall and IDS/IPS controls. The current network boundary, inherited implementation and any exceptions should be supported by AHS/AVS network security evidence rather than historical DISC architecture statements.`

### 15. Web Application Firewall (PDF p. 9)
- **Most important correction:** Michael understands STARS uses **Apache HTTP Server with ModSecurity** as its WAF. The old note treats Cisco ASA firewall evidence as insufficient and doesn't mention this likely application-layer solution.
- **My edit:** Add ModSecurity as **ISD's current understanding**, not as already independently verified. Confirm `SecRuleEngine On` versus `DetectionOnly`, active OWASP CRS/rules, WAF logging and coverage for STARS/OSA/ORA. A Cisco ASA perimeter firewall is not by itself proof of WAF, and absence of an Azure WAF resource is not proof STARS lacks WAF.
- **Suggested replacement:** `ISD's current understanding is that STARS uses Apache HTTP Server with ModSecurity to provide web application firewall protections. Confirmation is needed regarding the effective rule configuration, enforcement mode, and coverage of all applicable STARS, OSA and ORA web endpoints. The existing Cisco ASA perimeter controls are assessed separately under Firewall/IDS/IPS.`
- **If the app did not respond:** Record no response to the October 29 WAF question. Keep the validation bounded to the missing ModSecurity configuration/route evidence, not a claim WAF is entirely absent.

### 16. Least Privilege for IAM (PDF p. 9)
- **What I already have:** The application team describes separate view/update permissions, fine-grained roles and special PII add-on permissions. November 5 ISD proposes Fully Implemented.
- **My edit:** The **application role matrix and restricted PII privileges** are the strongest justification here. ICAM/eAuth authentication alone isn't the least-privilege mechanism. Shorten the validation and use present tense after evidence review.
- **Suggested wording:** `The STARS role-based access model provides separate permissions for individual actions, including view/update restrictions and additional PII permissions. The documented role model supports the application's least-privilege implementation.`

### 17. SSO for Cloud Access (P Accounts) (PDF p. 10)
- **What I already have:** November 6 ISD ties privileged access to eAuth/ICAM, while the implementation text discusses Tenable scans instead of SSO.
- **My edit:** Keep the ICAM inherited-control rationale. Flag the unrelated implementation description for correction. Confirm the actual AVS privileged P-account sign-in and any break-glass/local admin exceptions through ICAM/AVS before final signoff.

### 18. Platform Audit Logging (PDF p. 10)
- **Reviewer correction:** This is **AHS/AVS-owned**, not solely STARS application-owned. The November 6 ISD note repeats the 2025 Auditable Events Form request.
- **My edit:** Cite actual inherited AVS/vCenter/NSX/platform logging and FNA Splunk feeds if AHS/Splunk provides them. If the **only** pending request is the form review, cross-reference **#3** and do **not** create a second Partial implementation finding.
- **Suggested replacement:** `Platform audit logging for FNA AVS is managed under the inherited AHS/AVS infrastructure controls. Available FNA Splunk onboarding evidence should be reviewed for the applicable STARS platform sources. The 2025 Auditable Events Form review remains tracked under control #3 only.`

### 19. Host Audit Logging (PDF p. 10)
- **What I already have:** Host events are described in the AU SOP and Splunk is receiving STARS logs, but some Apache/web-server and OS-related events appear to be retained locally.
- **My edit:** Distinguish actual **required host sources** that are missing from a mere unreviewed form. Verify Windows/Linux guest coverage and retention through Splunk/AVS. Cross-reference #3 for paperwork, but make a separate finding only if a required host log feed is actually missing.

### 20. Database Audit Logging (PDF p. 10)
- **What I already have:** The November 6 note says database logs go to FNA Splunk across INTEG, UAT and Production. Other AU SOP material describes Common DB/SQL events retained locally rather than centrally forwarded.
- **My edit:** Replace broad `all logs` wording with the *actual* covered SQL audit categories, if confirmed. Determine whether the local-only events are required in Splunk or are reviewed through approved alternative procedures. The form review stays under #3.

### 21. Application Audit Logging (not separately identifiable in this PDF)
- **My edit:** I should check whether the latest Excel workbook removed or merged this historical control. I should **not** paste an October draft into a row I cannot locate. If still present, rely on application/Tomcat source evidence and reference #3 for the shared form.

### 22. Endpoint Security / AV (PDF p. 10)
- **Reviewer instruction:** Work with **SecEng, including UV**, to confirm **every in-scope STARS Windows VM is onboarded to Microsoft Defender for Endpoint (MDE)**.
- **My edit:** Compare the authoritative AVS Windows guest inventory against the MDE device list, including onboarded state, sensor health and last-seen time. Tanium or Nessus onboarding does **not** prove MDE enrollment.
- **If missing hosts:** Put the actual host list and evidence in the **Additional Evidence** tab or an approved restricted location; note the count and reference in final validation. Do not place sensitive host identifiers in a shared GitHub document.
- **Suggested wording:** `ISD is reconciling the current STARS Windows VM inventory against Microsoft Defender for Endpoint onboarding and sensor health. Any in-scope Windows hosts not onboarded or reporting health will be documented in Additional Evidence and referenced in the final results.`

### 23. Storage Security (PDF pp. 10-11)
- **Reviewer correction:** To our knowledge, STARS uses AVS **VMware virtual machines** rather than separate **Azure-native Storage Accounts**. The current ISD question asks whether all storage accounts are publicly accessible, which may not apply.
- **My edit:** Verify the inventory first. If there are no relevant Azure Storage Accounts and the requirement is specifically about that service, document a **narrow N/A**. If the row is a general storage-protection requirement, AVS vSAN, SQL disks/files and backups **still** need applicable protections. Do not automatically mark all storage security N/A.
- **Suggested note:** `STARS is hosted on FNA AVS and no separate Azure-native Storage Account has been identified within the documented STARS application scope. Applicability of Azure Storage-specific checks should be confirmed; protection of AVS/VM, SQL and backup storage remains addressed through the applicable inherited and system controls.`

### 24. Database Security (PDF p. 11)
- **Reviewer instruction:** Look at the **SQL Server 2022 results** under VM/Server Hardening; use **Tanium and Tenable** to identify SQL database servers and outstanding findings.
- **My edit:** The implementation currently discusses database logging rather than the whole DB security control. Use current SQL build/patch information, scan dates, access restrictions, audit, encryption and remediation tickets. Do not just ask if CMKs are enabled again.
- **Suggested wording:** `ISD identified SQL Server 2022 within STARS VM/Server Hardening scan results. Current Tenable and Tanium evidence should be used to identify affected database hosts, applicable security findings, remediation status and exceptions. Database encryption, access controls and auditing will be assessed using the corresponding SQL/DBA evidence.`

### 25. Limiting Public Access (PDF p. 11)
- **Reviewer instruction:** Check the **Tenable dashboard** for actual publicly accessible assets. Public-facing STARS production entry points with a valid business purpose can satisfy this control; unapproved exposure cannot.
- **My edit:** Replace blanket language questioning whether *any* resource has public access with a list of **expected public web/app entry points versus backend/management assets**. Validate exposure and rationale, then pass or document the exact missing restriction.
- **Suggested wording:** `STARS includes externally accessible application components supporting authorized use. ISD will compare the Tenable public-exposure inventory with the approved FNA AVS ingress architecture to verify that publicly accessible services are expected and appropriately restricted. Any unexpected resource exposure will be documented separately.`

### 26. Web Application Scanning (PDF p. 11)
- **What I already have:** Invicti reported scans for **ORA-UAT (Nov 1), STARS-UAT (Oct 29), and OSAWEB-UAT (Oct 22)**.
- **My edit:** Keep the actual scan evidence and correct future tense. Identify that these are **UAT results**, not automatically Production coverage. Dom is primary, JP secondary for any remaining AppSec scan questions. Do not open a generic question if current reports meet the defined scan scope.

### 27. Operating System Vulnerability Scanning (PDF p. 11)
- **What I already have:** November 6 ISD says STARS is onboarded to Tenable Nessus.
- **My edit:** Verify the **actual current AVS VM inventory and credentialed scan coverage**, not just tool availability. Use July STIG and November scans for evidence, with different dates/scopes explicitly stated. Correct `will be marked` after review.

### 28. Container Scanning (PDF pp. 10-11)
- **Potential contradiction:** One implementation narrative says containers are used to support **OSA/ORA deployment**, while the November 6 validation proposes **Not Applicable** because STARS uses no containers.
- **My edit:** Determine whether the description refers to **build/deployment containers** versus active in-scope runtime containers. If OSA/ORA images are within the boundary, identify the scanner; if not, document why the scanning requirement is genuinely N/A. Don't approve a blanket N/A before reconciling that statement.

### 29. Cloud Platform Security Scanning (PDF p. 11)
- **Reviewer correction:** **AHS/AVS inherited control**, like cloud hardening and platform logging.
- **My edit:** Do not use a Splunk monitoring paragraph as proof of cloud-platform scanning. Ask the AHS/AVS owner for current platform posture/baseline evidence and clarify guest scan responsibilities. The old ISD request for CIS/ASC implementation should be corrected to reflect actual current platform owner and benchmark scope.

### 30. Static Application Security Testing (PDF pp. 11-12)
- **What I already have:** November 6 ISD states STARS code is onboarded to **SonarQube**. The old implementation description includes **MariaDB/backup** material that is not evidence of SAST.
- **My edit:** Base validation on SonarQube reports and covered STARS/OSA/ORA repositories. Flag the unrelated implementation text rather than copying it. The November 6 SonarQube results (**7 vulnerabilities, 871 Security Hotspots**) need separate disposition under #42. Use Dom/JP.

### 31. Code Repository (PDF p. 12)
- **What I already have:** The updated application description says **FNA/USDA GitHub** manages source for STARS, OSA and ORA. This answers the repository product question.
- **My edit:** Replace future tense with supported present/past tense. Only check permissions/branch protections if the specific checklist control requires that proof; no generic app-team follow-up needed.
- **Suggested wording:** `The application team confirmed use of FNA GitHub as the source-code repository for STARS, OSA and ORA application/database code. This supports the documented code-repository requirement.`

### 32. Security Information Event Monitoring (PDF p. 12)
- **What I already have:** The ISD note records Splunk onboarding and requests review of the 2025 Auditable Events Form.
- **My edit:** Keep operational Splunk/SIEM evidence, but avoid claiming **every source** is forwarded until the actual event categories are reconciled. **Cross-reference #3**, not another form-only Partial finding. Any genuinely missing required detection must be separate and specific.

### 33. DevSecOps Tools (PDF p. 12)
- **What I already have:** STARS uses **Jenkins CI/CD**; other documented tools include SonarQube, Invicti and Tenable. The November 6 request asks what tools exist besides Jenkins.
- **My edit:** Consolidate tools from evidence already in the document instead of reopening a broad question. Correct tool purposes: SonarQube = SAST, Invicti = DAST, Tenable = infrastructure/vulnerability scanning (not simply another SAST tool). Note the original question as unanswered if applicable.

### 34. Multi-Factor Authentication (PDF p. 12)
- **What I already have:** OCIO **ICAM/eAuthentication** is an inherited identity service, and November 6 proposes Fully Implemented.
- **My edit:** Document phishing-resistant MFA for the user populations where it's actually enforced. The same SOP describes **nonbadged contractor investigators using eAuth username/password** and a lower AAL, so I should not say all user populations have PIV without a current policy exception/clarification.
- **If inherited evidence is sufficient:** Record implementation, not a speculative gap; check exceptions only where material to the exact MFA requirement.

### 35. Password Policy (PDF pp. 12-13)
- **Direct reviewer grammar correction:** Change `This item will be marked fully implemented` because it sounds unfinished.
- **What I already have:** FNS I-GSS/Active Directory Group Policy and OCIO ICAM/eAuth password requirements appear in the SSP/SOP. Note that AAL/MFA and password policy are related but different controls.
- **Suggested wording (after evidence check):** `ISD reviewed the documented OCIO ICAM/eAuthentication and FNS I-GSS password-policy implementation applicable to STARS. The inherited identity/password requirements support implementation of this control for the covered account population.`
- **Separate check:** Local SQL/service accounts and non-PIV users if the applicable password policy differs.

### 36. PII Storage and Protection (PDF p. 13)
- **What I already have:** The current cell mainly describes AD **password policy**, not PII storage controls. The PIA/SSP separately says PII is encrypted and restricted.
- **My edit:** Bring in actual PII location, database/field encryption, backup protection, least-privilege data access and key ownership. Keep the November 6 unanswered CMK question as a tracked request if there was no response. Don't equate Microsoft-managed encryption with automatically failing the control without verifying policy applicability.

### 37. Federated Identity (PDF p. 13)
- **What I already have:** eAuthentication/ICAM Shared Services describes non-organizational identities; some historical IA controls in the SSP are marked N/A.
- **My edit:** State what STARS actually inherits from ICAM and which STARS user groups use it. Avoid marking federation implemented for all paths just because ICAM exists; avoid assuming N/A if external federated authentication is documented. Correct future tense once confirmed.

### 38. Device Posture-Based Access (PDF p. 13)
- **Reviewer correction:** Our team previously treated this as inherited from **eAuth and Splunk**. Michael suggested checking with **UV and Jonathan**.
- **My edit:** Replace the open-ended question asking whether it is N/A with a reference to the **prior inherited-control determination**, then check whether the relevant device signal affects access decisions. Splunk visibility alone does not necessarily establish active device-posture enforcement, so the exact inherited control/evidence matters.
- **Do not reopen the entire application-team question** if UV/Jonathan can confirm the earlier disposition.

### 39. Software Asset Inventory Automation and Reconciliation (PDF p. 13)
- **What I already have:** November 6 ISD says **Tanium can detect installed STARS software** and AVS assets are managed by infrastructure.
- **My edit:** Change tool-capability wording into actual **scope evidence** if available, meaning the current VM/software inventory and reconciliation process. Current response can be short if infrastructure confirms coverage; do not repeat a threat-hunting paragraph.

### 40. Threat Hunting (PDF p. 13)
- **What I already have:** STARS is described as onboarded to Splunk, with the 2025 form still mentioned.
- **My edit:** Under Michael's instruction, do **not** duplicate the form gap. Cross-reference #3. Only leave a separate issue if ISD confirms STARS is excluded from a required threat-hunting process or relevant telemetry is truly missing.

### 41. SDLC Security Capabilities (PDF p. 13)
- **What I already have:** The updated description says **SonarQube daily**, **Invicti UAT monthly**, and **Tenable multiple times per week in lower environments, weekly in Production**.
- **My edit:** Keep the documented evidence, correct SonarQube=SAST and Invicti=DAST, and avoid calling Tenable SAST. If the control asks for security gates, confirm the Jenkins integration/quality gate rather than assuming any scan automatically blocks builds. Update future tense after validating.

### 42. Vulnerability Management (PDF p. 13)
- **This is my biggest technical follow-up.** The November 6 ISD scan results give specific findings; I should show that I reviewed them and identify next remediation work, not just paste severity totals into final validation.

| Source in latest PDF | Result |
|---|---|
| Nessus, Nov 6, 2026 | **1,191 reported findings: 283 Critical, 717 High, 181 Medium, 10 Low** |
| Invicti ORA-UAT, Nov 1 | **0 reported vulnerabilities** |
| Invicti STARS-UAT, Oct 29 | **0 reported vulnerabilities** |
| Invicti OSAWEB-UAT, Oct 22 | **0 reported vulnerabilities** |
| SonarQube, Nov 6 | **7 vulnerabilities and 871 Security Hotspots** |

- **My edit:** Explicitly say these are **dated scan results**, not necessarily 1,191 currently overdue issues. Reconcile which findings are still open, duplicates, affected guest versions, severity, remediation timelines, approvals and ownership.
- **Important nuance:** The **871 hotspots are not automatically vulnerabilities**; they need security review. Keep UAT Invicti coverage distinct from Production scanning.
- **Suggested addition:** `ISD reviewed current enterprise security-tool findings dated November 6, 2026. STARS has Nessus, Invicti and SonarQube results documented in the checklist. Current open Critical/High findings, Security Hotspot dispositions and overdue remediation will be reconciled to the responsible platform/application teams and approved exceptions before final closure.`

### 43. Attribute Visibility / Analytics (PDF p. 14)
- **What I already have:** The current ISD note just repeats Splunk onboarding and the 2025 form review.
- **My edit:** If this is *only* the same open form, **reference #3** and do not call this separately Partial. If the item requires specific attribute analytics, check that distinct capability with SOC/ICAM using existing data and only record a real gap if absent.

### 44. Identity Risk Profile (PDF p. 14)
- **What I already have:** ICAM/eAuth inherited implementation and IAL2/AAL2 documentation. The validation also discusses nonbadged contractor investigators using eAuth username/password without PIV.
- **My edit:** Fix confusing language that appears to say **AAL1 users can use PIV**, then immediately says they have no PIV cards. Accurately distinguish identity proofing, AAL, risk-profile requirements and the specific contractor authentication exception. Do not claim phishing-resistant MFA for this population without evidence.
- **Check:** OCIO ICAM risk-policy owner and what the STARS control actually requires. Don't mark it failed merely because a user population differs if approved policy/inheritance covers it.

### 45. Automated Access Revocation (PDF p. 14)
- **What I already have:** STARS inherits OCIO ICAM/eAuth and SSP/AC SOP discusses HR-triggered EAD account disablement.
- **My edit:** Change future tense only after verifying the inherited account-termination process; verify whether application-level roles and privileged SQL/local accounts are also revoked as required. If not established, record that precise evidence limitation rather than an automatic gap.

### 46. Database Backup (PDF p. 14)
- **What I already have:** The app says this item is **Not Applicable** because STARS uses **SQL Server on AVS**. Historical CP/BIA states RTO about **96 hours** and RPO **24 hours** for listed STARS functions.
- **My edit:** Determine whether the checklist requirement is narrowly about an **Azure PaaS database geo-redundant backup feature**, in which case that particular feature may genuinely be N/A. But **SQL Server running on an AVS VM still needs backup/restore evidence**, even if a specific PaaS SKU feature is inapplicable.
- **Do not replace with Fully Implemented automatically.** Link the proper AVS/SQL backup control, retention, encryption, backup owners and restore-test evidence.

### 47. Log Alerts for Policy Changes (PDF p. 14)
- **What I already have:** This note again repeats the same Splunk/2025 form request.
- **My edit:** Use the reviewer rule: **track the form under #3**. Separately confirm that necessary AVS/NSX/security-policy change alerts are actually active through AHS/ISD Splunk if the control requires them. A duplicated unanswered form is not its own technical gap.

### 48. Alert Email Address (PDF p. 14)
- **What I already have:** November 9 ISD asks the app team to list the POCs who receive STARS security alerts.
- **My edit:** First check the **existing Splunk alert recipients/distribution list** and ownership internally. If the application team didn't answer the November 9 request, record that and document actual alert-recipient evidence from ISD. Do not paste recipient addresses or sensitive routing information in a broadly available repository.

### 49. Diagnostic Logs Are Not Enabled (not separately identifiable in this PDF)
- **My edit:** Verify whether this historical row remains in the live checklist or was merged/removed. If it is present, the Azure App Service-specific wording may be N/A for AVS, but VMware platform, OS, SQL and application logs still have to be evaluated. Do not create a new finding from the old draft without confirming the row.

### 50. Other (not separately identifiable in this PDF)
- **My edit:** Check the latest workbook for this historical placeholder. Do not add an unrelated requirement or say it was completed unless there is an actual current entry.

## My targeted grammar and wording cleanups for column J

These are the patterns I spotted that should be fixed consistently **without changing the technical meaning**:

| Current wording/pattern | Better wording / action |
|---|---|
| `This item will be marked fully implemented` | `ISD reviewed [specific evidence] and determined that the control is implemented for [scope].` **Only after actual validation.** |
| `onBoarded` / `on boarded` | `onboarded` |
| `Appication`, `pleas review`, inconsistent `ISD/ISO` | `Application`, `please review`, `ISD` when that is the intended team |
| `STARS uses OCI(O) ICAM eduth services` | `STARS uses OCIO ICAM/eAuthentication services` (verify the actual inherited service name before finalization) |
| `ISD Splunk is receiving all the logs` | `STARS is integrated with FNA Splunk for the documented [specific event types].` **Only claim all logs if source-by-source evidence supports it.** |
| `Auditable Events Form filled in 2023` | `2025 STARS Auditable Events Form` in accordance with the updated PDF |
| `STARS is hosted at DISC` where present tense is used | `STARS is hosted on FNA AVS` for current hosting; retain DISC only in a clearly labeled historical quote |
| `Tenable is SAST` | `Tenable performs vulnerability scanning; SonarQube performs SAST and Invicti performs DAST.` |
| `No containers`, without addressing OSA/ORA deployment | `Confirm whether OSA/ORA container images or runtime workloads are in scope before recording Not Applicable.` |
| `No database backup is needed because STARS uses AVS` | `The PaaS-specific backup feature may be Not Applicable; SQL Server backup/recovery is reviewed under the applicable AVS/SQL contingency controls.` |
| Unanswered Action Required copied into every logging control | One outstanding **#3 Auditable Events** note, with cross-references elsewhere |
| AHS-owned infrastructure request addressed to STARS developers | Reassign validation to **AHS/FNA AVS** and reference inherited evidence |

## How I want the final results to read

### If I have evidence and can close the control

> `ISD reviewed [source and date] confirming [actual control implementation] for the applicable STARS/FNA AVS scope. This supports the final implementation determination. [Any separate approved exception, if applicable.]`

### If there was no application-team reply, but internal evidence is adequate

> `The application team did not provide an additional response to ISD's [date] annual request. However, [specific existing ISD/AHS/ICAM/security-tool evidence] supports [supported implementation result]. The lack of a response does not establish an additional technical gap.`

### If the evidence actually identifies something missing

> `Based on [specific report/configuration and date], [specific required control] is not implemented for [defined asset/route/user population]. This issue is assigned to [owner] for [remediation or approved exception], referenced in [controlled evidence location].`

### If the control is inherited from AHS/AVS

> `STARS receives the applicable [control] through AHS-managed FNA AVS infrastructure. ISD reviewed [shared-control artifact] to establish applicability to STARS. Guest OS and application-specific obligations are evaluated separately where required.`

### If the only unresolved issue is the Auditable Events Form

> `The remaining 2025 Auditable Events Form review is tracked under Auditable Events Form (#3). No additional implementation gap is asserted for this control on that basis alone.`

## Before I hand this over

- [ ] Ask my teammate to open the **current Excel file** beside these notes and compare actual cell text before pasting any replacement wording.
- [ ] Point her to **the application-team response column** so she can identify which specific October/November Action Required requests never received responses.
- [ ] Make **P0 items (#3, #8, #11, #15, #22, #24, #25, #42)** the first edits/validation activities.
- [ ] Make sure **Dom primary / JP secondary**, **AHS/AVS**, **UV/SecEng** and **UV/Jonathan** are documented in the relevant POCs.
- [ ] Use **Additional Evidence** for approved sensitive host-level findings rather than putting raw vulnerabilities or internal architecture details in this document.
- [ ] Do the **column J grammar cleanup** and remove unnecessary `will be` wording only after completing the corresponding validation.
- [ ] Confirm the three historical rows **#21, #49 and #50** actually exist in this version of the worksheet.
- [ ] Leave my teammate with a specific evidence location and a next owner for any unresolved control instead of a generic request to 'check with the app team'.

---

**Personal reminder:** I have already reviewed the source notes, identified the current FNA AVS/inherited-control corrections, and pulled the documented scan results into this edit plan. What remains is to apply the corrections to the *live workbook*, reconcile the unanswered app responses, validate specific tool/owner evidence, and obtain Michael's final approval. I should not present any of those steps as already complete.