# STARS checklist final validation: control-by-control reasoning for the review meeting

**Prepared:** November 20, 2026  
**Use:** My explanation of how I arrived at the STARS Final Validation wording, what in the application team's response supports it, and how I can explain it during the meeting. This is a **meeting aid**, not a fresh technical verification or an attempt to change the already drafted final-validation conclusions.

**Primary source:** Current, reviewer-reviewed, 14-page `Scanned Documents.pdf` (the application team's implementation descriptions, ISD initial validation, and Action Required notes). **Working output being explained:** [STARS Final Validation 1–50](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_final_validation_controls_01-10_2026-11-19.md). [Detailed source traceability](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_updated_pdf_final_validation_handoff_2026-11-19.md). **Reviewer direction:** Michael's November 10 feedback.

## Three distinctions to remember when presenting

- **Implementation described vs. independently verified:** An SSP/SOP statement, a dated ISD tool result, and a live configuration test are different evidentiary strengths. I can explain what I used without pretending I personally ran AVS or scanner queries.
- **An unanswered application-team update is not automatically a missing control:** The annual team had one review round. A real gap requires evidence of a missing required safeguard, not just lack of an extra confirmation message. The actual POC response column is the source for saying which questions went unanswered.
- **Current platform ownership:** STARS is hosted in **FNA Azure VMware Solution (AVS)**. The old DISC/CEC descriptions appear in SSP excerpts but should not be presented as current hosting. AHS owns relevant inherited AVS infrastructure safeguards; STARS owns application-level mechanisms.

**Layout below:** For each control I include the source location, the team's statement, ISD's initial action, the central claim in Final Validation, my reasoning, and an explanation I can say aloud. Text labeled `Source summary` is a paraphrase of the scanned PDF and existing evidence trace, not an exact quotation.

## Controls 1–25

### 1. Complete Inventory

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 1.  
**Application team / source summary:** The updated implementation describes STARS/OSA/ORA components and states AVS hosting. Virtual machines are described in CP/SSP rather than a hardware inventory; a software spreadsheet is referenced in column O.

**What ISD originally noted or asked:** 2026-11-09: Infrastructure Team asked to review inventory in Additional Evidence and provide updates.

**The claim I was supporting in Final Validation:** The application team documented STARS application components and FNA AVS hosting, with virtual-machine inventory information referenced in the Contingency Plan and SSP and the software inventory referenced in the supporting spreadsheet.

**Why I wrote it that way:** The application supplied references to a real inventory: AVS components, virtual-machine details in the SSP/Contingency Plan, and a software spreadsheet. That supports the existence of inventory management. The later Infrastructure review request was an update/reconciliation step, not evidence that the inventory had never been created.

**How I'd explain it in the meeting:** I based this on the system-description and inventory references, then treated the unanswered or unshown inventory review as separate from the actual control. I did not find a named missing server in the reviewed record.

**Important limitation if questioned:** The PDF references an inventory; it does not show a live AVS-to-inventory reconciliation. I cannot say every VM and software asset was independently matched.

---
### 2. Network Architecture

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 1.  
**Application team / source summary:** The application narrative refers to VM diagrams in the contingency plan and SSP; current FNA AVS paths are not apparent from that reference alone.

**What ISD originally noted or asked:** 2026-10-27: Application Team asked to review network diagram in Additional Evidence.

**The claim I was supporting in Final Validation:** The application team identified existing network and virtual-machine architecture documentation within the STARS SSP and Contingency Plan.

**Why I wrote it that way:** The app team points to architecture diagrams in the SSP and CP. An architecture document exists, although the underlying narrative still mentions DISC. My note distinguishes evidence of documentation from the separate question of whether that document accurately represents current AHS/FNA AVS networking.

**How I'd explain it in the meeting:** I wrote that we had architecture documentation because the app team cited its location. I also called out the historical hosting references because STARS had moved to AVS, so I did not want to say the old diagram was verified as current.

**Important limitation if questioned:** I did not verify an actual NSX route diagram or current OSA/ORA connectivity from a read-only AVS session.

---
### 3. Auditable Events Form

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 1-6.  
**Application team / source summary:** AU SOP Appendix A lists auditable events, 12 months active and 18 months cold retention for multiple categories. Examples indicate events marked Not Implemented or Not Applicable and some application/FNS Common DB events not centrally sent to Splunk.

**What ISD originally noted or asked:** 2026-10-27: ISD says the Auditable Events Form was completed in 2025 and requests app-team review. This is the common outstanding form used in many other validations.

**The claim I was supporting in Final Validation:** STARS maintains an Auditable Events Form within the Audit and Accountability SOP, Appendix A, documenting auditable event categories, applicability, and retention requirements.

**Why I wrote it that way:** The AU SOP Appendix A contains the detailed event matrix and retention categories. Some categories were not implemented or locally retained, and the 2025 form review was requested. I kept these as distinct facts. The reviewer specifically wanted one Auditable Events issue rather than turning the same outstanding form into multiple audit-control findings.

**How I'd explain it in the meeting:** I could point to the AU SOP and its event matrix. The 2025 form already existed. The question was whether that form still reflected the environment and whether any required events were truly missing, not whether STARS had zero audit logging.

**Important limitation if questioned:** A category marked Not Applicable or locally stored is not automatically noncompliant. Need to match to the requirement before calling it a gap; response status must come from the actual application reply column.

---
### 4. Data Flow Diagrams

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 6.  
**Application team / source summary:** SSP Section 9 describes STARS data-flow and block diagrams, OSA/ORA external applications and REST/HTTPS interfaces to the core system.

**What ISD originally noted or asked:** 2026-10-27: Application Team asked to review DFD in Additional Evidence.

**The claim I was supporting in Final Validation:** The STARS SSP, Section 9, documents two system flow diagrams identifying application components, external interfaces, data exchanges, and associated communication paths.

**Why I wrote it that way:** SSP Section 9 explicitly describes system-flow diagrams and the STARS, OSA and ORA interfaces, including REST/HTTPS communication. That is positive documentary evidence. The additional annual review request was about an updated diagram, which should not be rewritten as if no diagram exists.

**How I'd explain it in the meeting:** I referenced the SSP flow-diagram section because it directly answers whether documented data flows exist. I kept the current-architecture caveat because an older SSP drawing may predate the AVS migration.

**Important limitation if questioned:** The source establishes documented diagrams, not an independently verified current list of every network interface or data flow.

---
### 5. Network Segmentation

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 6-7.  
**Application team / source summary:** Implementation narrative cites DISC-era segmentation, while newer source elsewhere explicitly places development through Production in Azure AVS.

**What ISD originally noted or asked:** 2026-10-27: Application Team asked to confirm AVS hosting and update segmentation description.

**The claim I was supporting in Final Validation:** STARS is hosted within FNA AVS. Network segmentation is an inherited infrastructure responsibility managed through the applicable AHS/AVS network security controls.

**Why I wrote it that way:** The source describes segmentation, boundaries and DMZ principles, but its hosting explanation is rooted in DISC/CEC. Since the system runs in FNA AVS, the current network segmentation control belongs with AHS/AVS. The correct distinction is inherited implementation versus the application team's stale infrastructure description.

**How I'd explain it in the meeting:** I was not saying segmentation disappeared in the migration. I was separating an older architecture description from the AVS owner who actually manages NSX, network boundaries and the relevant inherited protections.

**Important limitation if questioned:** Historic firewall/DMZ text is not proof of the current AVS firewall rules or segment policies. No confirmed segmentation failure was evidenced.

---
### 6. Use of GFE for Application Development

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 7.  
**Application team / source summary:** The GFE row cites legacy STARS hosting/PII documentation but does not itself prove development-device policy.

**What ISD originally noted or asked:** 2026-10-27: Application Team asked if GFE is used for development/maintenance.

**The claim I was supporting in Final Validation:** The implementation description references STARS hosting and security protections but does not directly address the use of Government-Furnished Equipment for application development and maintenance.

**Why I wrote it that way:** The original ISD question explicitly asked whether Government-Furnished Equipment is used for development. The app's narrative did not answer that device-use question. This is a personnel/developer-device requirement, not the question of whether STARS runs on VMware.

**How I'd explain it in the meeting:** I wrote the final note narrowly because I could not verify GFE use from the text, but I also had no evidence that developers were working from unauthorized devices. A blank response is not a discovered device violation.

**Important limitation if questioned:** This one is limited evidence. Do not claim verified compliance or a known non-GFE device without an appropriate policy or device record.

---
### 7. Change Control Board

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 7.  
**Application team / source summary:** STARS PIA and access-control narratives are in implementation; the ISD validation references a recent reviewed change.

**What ISD originally noted or asked:** 2026-10-27: ISD states this will be marked Fully Implemented and cites a STARS CCB request approved October 22, 2026.

**The claim I was supporting in Final Validation:** STARS follows the established Change Control Board process for applicable system and application changes.

**Why I wrote it that way:** The current ISD observation cites actual change request CR#202610151601, dated October 22, 2026, rather than just a generic statement that a CCB process exists. A specific approved change is stronger evidence that the process is operating.

**How I'd explain it in the meeting:** I used the named CCB example because the checklist itself recorded it, and that supports the implementation conclusion more directly than saying there is a change-management policy.

**Important limitation if questioned:** A single sampled change supports the process but does not prove every historical change complied. Confirm that the referenced approval record is the one accepted by the reviewer.

---
### 8. Encryption in Transit

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 7.  
**Application team / source summary:** SSP states TLS 1.2 or greater enforced at webservers for STARS, OSA and ORA; internal flows use HTTPS and an AJP path protected by shared secret.

**What ISD originally noted or asked:** 2026-10-27: Application Team asked whether TLS 1.2 or TLS 1.3 is enabled and for a TLS 1.3 timeline if not.

**The claim I was supporting in Final Validation:** ISD verified that STARS utilizes TLS 1.2 for encryption in transit, consistent with the application team's documented web-server configuration.

**Why I wrote it that way:** The app implementation describes TLS 1.2 or greater on STARS web endpoints. Separately, the user verified an observed TLS 1.2 connection. The evidence is positive for encrypted transport, but an observed TLS 1.2 connection does not prove TLS 1.3 is disabled. The federal TLS support requirement needs that distinction.

**How I'd explain it in the meeting:** I wrote that TLS 1.2 was verified because it was actually tested, not inferred from a certificate. I did not claim TLS 1.3 was absent from every STARS, OSA and ORA endpoint based on one negotiated protocol.

**Important limitation if questioned:** A negotiated TLS 1.2 session is not an exhaustive supported-protocol scan. No blanket TLS 1.3 failure can be established without endpoint-by-endpoint evidence.

---
### 9. Encryption at Rest

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 7.  
**Application team / source summary:** The app description explicitly says PII fields such as SSN/DOB are encrypted while VM-level encryption was not enforced, with ICB assessing options. PIA elsewhere claims all PII encrypted at rest.

**What ISD originally noted or asked:** 2026-10-27: App team asked for estimated time until all applicable data is encrypted at rest.

**The claim I was supporting in Final Validation:** The application team documented field-level encryption for sensitive STARS information, including Social Security numbers and dates of birth.

**Why I wrote it that way:** The STARS implementation specifically describes field-level encryption for sensitive data, including SSNs and dates of birth, while also saying VM-level encryption had not been enforced. These are two different layers. AVS datastore encryption is another layer again and comes from platform context rather than the app team's field-encryption statement.

**How I'd explain it in the meeting:** I kept both positive and limiting facts. I did not write 'all STARS data is unencrypted' because the app team explicitly documented encryption. I also did not write 'everything is encrypted' because their VM-level caveat exists.

**Important limitation if questioned:** Application field encryption, SQL encryption, VM encryption and AVS datastore encryption are not interchangeable. The source does not establish complete encryption coverage.

---
### 10. PKI Management

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 7-8.  
**Application team / source summary:** Source states STARS handles PII and asks about customer-managed keys, but cites historical DISC docs and unrelated code-scanning material.

**What ISD originally noted or asked:** 2026-10-27: Application Team asked if PII resources are encrypted with USDA-managed customer-managed keys.

**The claim I was supporting in Final Validation:** STARS processes sensitive information, and the supporting SSP and PIA describe encryption protections for applicable PII.

**Why I wrote it that way:** The original question asked about USDA-managed Customer-Managed Keys for sensitive information. The quoted implementation response discusses tools and historical environment information, not the actual key-management architecture. Encryption existence and key ownership are separate control assertions.

**How I'd explain it in the meeting:** I documented that encryption is described elsewhere, but the record does not show which keys protect which data sets or that USDA-managed CMKs are used. That is why I did not assert either that encryption is missing or that CMK compliance is demonstrated.

**Important limitation if questioned:** No verified CMK inventory, key-owner evidence or applicability determination in this particular response.

---
### 11. VM/Server Hardening

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 8.  
**Application team / source summary:** STIG compliance scan dated July 23, 2026 reports High/Medium findings for SQL Server 2022, Windows Server 2016/2019/2022, MongoDB 8.x, RHEL 8 and Apache 2.4.

**What ISD originally noted or asked:** 2026-11-09: ISD asks application team to address applicable open findings or document remediation risk and justification.

**The claim I was supporting in Final Validation:** The STARS implementation documentation describes centrally managed antivirus protections and security controls for hosted servers. ISD obtained STIG compliance scan results dated July 23, 2026, identifying High- and Medium-severity configuration findings affecting SQL Server 2022, Windows Server, RHEL, MongoDB, and Apache components.

**Why I wrote it that way:** The checklist has a dated July 23 STIG/compliance scan covering Windows, Linux, SQL Server, MongoDB and Apache. Those results are real assessment evidence. The reviewer wanted them reconciled with current Tenable/Tanium remediation, not treated as proof that every old finding was still open.

**How I'd explain it in the meeting:** I cited the July STIG results to show host hardening was assessed, then avoided describing those historical findings as all overdue. Their current status is a separate result, not something the July scan itself proves.

**Important limitation if questioned:** Historical STIG counts and November Nessus vulnerabilities are different datasets. Avoid adding them or assigning today's remediation status from old screenshots.

---
### 12. Cloud Platform Hardening

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 8.  
**Application team / source summary:** Narrative mostly discusses enterprise identity and legacy DISC backups, not an AVS baseline; ISD says it cannot access AVS subscription.

**What ISD originally noted or asked:** 2026-10-28: ISD asks whether CIS 1.3.0 and ASC Default were implemented.

**The claim I was supporting in Final Validation:** STARS currently operates within FNA Azure VMware Solution (AVS). Per the ISD reviewer's clarification, cloud-platform hardening is an inherited AHS/AVS infrastructure responsibility rather than a control independently administered by the STARS application team.

**Why I wrote it that way:** The item uses older application identity/hosting text but the latest environment is AVS. The reviewer identified AHS as responsible for AVS platform hardening. The documented shared-service control is relevant even where an application team cannot access the Azure subscription.

**How I'd explain it in the meeting:** I described platform hardening as inherited because Mike explicitly corrected the owner. I kept separate the guest operating system and STARS application hardening, which do not disappear under an inherited platform baseline.

**Important limitation if questioned:** The PDF does not show a current AHS benchmark compliance export or prove all CIS/Defender recommendations are satisfied.

---
### 13. Cloud Service Offerings

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 8-9.  
**Application team / source summary:** Narrative spans legacy CEC and authentication descriptions rather than a definitive catalog of deployed cloud services.

**What ISD originally noted or asked:** 2026-10-28: App Team asked to identify any additional cloud offerings beyond Azure.

**The claim I was supporting in Final Validation:** The current STARS checklist identifies FNA Azure VMware Solution (AVS) as the hosting environment for the application. The submitted implementation narrative also describes enterprise identity, access controls, and supporting infrastructure relationships.

**Why I wrote it that way:** The current evidence clearly identifies FNA AVS as the STARS hosting platform; the row's long identity/hosting narrative is not a complete external cloud-service catalog. A lack of a second-cloud-service list is not evidence an unauthorized service is being used.

**How I'd explain it in the meeting:** I recorded the known hosting environment and avoided inventing other cloud services. The question was about the use of offerings, and the record primarily supports the AVS environment.

**Important limitation if questioned:** No exhaustive external SaaS/infrastructure service inventory is provided in this row; do not claim there are zero additional services without support.

---
### 14. Firewall/IDS/IPS

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 9.  
**Application team / source summary:** The implementation discusses DISC-era DMZ, FNS IDS and Cisco ASA perimeter, while also stating Dev, INTEG, Demo, UAT and Prod are on AVS.

**What ISD originally noted or asked:** 2026-10-29: Application Team asked to confirm AVS hosting and update implementation statement.

**The claim I was supporting in Final Validation:** The STARS SSP and security documentation describe perimeter firewall, DMZ, and intrusion detection protections, including historical Cisco ASA and agency network boundary controls. The implementation narrative also identifies FNA AVS as the current hosting environment for STARS application environments.

**Why I wrote it that way:** The SSP explains firewalls, IDS and DMZ protections in older DISC/FNS terminology. The reviewer explained the current AVS firewall/IDS/IPS responsibility is inherited from AHS. The source demonstrates a documented approach to boundary protection but not current AVS rule details.

**How I'd explain it in the meeting:** I separated existing enterprise perimeter protections from the historical provider descriptions so the final cell does not imply STARS is still hosted at DISC or that the app team operates AVS network controls.

**Important limitation if questioned:** No current AHS ruleset, NSX policy, or IDS alert evidence is present in that implementation paragraph.

---
### 15. Web Application Firewall

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 9.  
**Application team / source summary:** Source cites Cisco ASA and traditional perimeter firewalls but does not prove effective Layer 7 WAF. Separate source text references OWASP Core Rule Set and ModSecurity audit logging on Apache.

**What ISD originally noted or asked:** 2026-10-29: App Team was asked whether a WAF exists and, if so, details.

**The claim I was supporting in Final Validation:** The STARS documentation identifies perimeter protections, including Cisco ASA firewalls, and separately references Apache ModSecurity audit logging on the web servers. ISD's current understanding, consistent with the November 10 reviewer feedback, is that Apache HTTP Server with ModSecurity provides the STARS web application firewall capability.

**Why I wrote it that way:** The SSP mentions Cisco ASA, a network firewall, while the AU SOP references Apache ModSecurity logging. Reviewer feedback identifies Apache ModSecurity as the STARS web-layer WAF mechanism. These are different functions, so I did not use Cisco ASA alone as evidence of a WAF.

**How I'd explain it in the meeting:** I wrote that ModSecurity is the identified WAF technology because the checklist contains related Apache audit evidence and Mike named the implementation. I did not jump from 'ModSecurity log exists' to 'every site is in blocking mode.'

**Important limitation if questioned:** The source does not establish all STARS/OSA/ORA endpoints, loaded rules, Prevention/Detection behavior, or whether every request passes through ModSecurity.

---
### 16. Least Privilege for IAM

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 9.  
**Application team / source summary:** Source describes per-action view/update permissions and separate roles to limit access to sensitive PII.

**What ISD originally noted or asked:** 2026-11-05: ISD proposes Fully Implemented; cites OCIO ICAM/eAuth and the STARS role model.

**The claim I was supporting in Final Validation:** The STARS implementation description documents a role-based access model designed around least privilege. Application activities are controlled by assigned roles, view and update permissions are separated, and access to sensitive PII requires additional permissions based on individual user responsibilities.

**Why I wrote it that way:** The implementation directly describes roles containing only required permissions, separate view and update rights, and additional privileges for sensitive PII. These details map to least privilege much better than a general claim that eAuthentication is enabled.

**How I'd explain it in the meeting:** I supported the control using the documented application role design. The ICAM authentication service establishes user identity, while the application's role matrix limits the actions an authenticated user can take.

**Important limitation if questioned:** An application role model is evidence of least privilege design, not a full audit of every actual user entitlement.

---
### 17. SSO for Cloud Access (P Accounts)

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 10.  
**Application team / source summary:** Implementation excerpt is copied from Tenable vulnerability scanning, not P-account SSO.

**What ISD originally noted or asked:** 2026-11-06: ISD proposes Fully Implemented and states Azure AVS access uses eAuth and ICAM.

**The claim I was supporting in Final Validation:** The existing ISD validation identifies enterprise eAuthentication as the sign-in method for access to the FNA AVS Azure subscription and documents STARS use of OCIO ICAM/eAuthentication services.

**Why I wrote it that way:** ISD's existing note states access to the AVS Azure subscription uses enterprise eAuthentication/ICAM. The pasted app paragraph about Tenable vulnerability scanning does not itself speak to SSO; I used the relevant ISD authentication observation instead.

**How I'd explain it in the meeting:** I anchored the final wording to the existing eAuthentication sign-in observation rather than the unrelated Tenable text. This is about cloud access, not proving every public STARS user follows the same route.

**Important limitation if questioned:** No exhaustive P-account/emergency access inventory or sampled privileged sign-in log in the PDF.

---
### 18. Platform Audit Logging

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 10.  
**Application team / source summary:** Implementation states OSA/ORA use containers for deployment and that application audits are forwarded through Splunk agents.

**What ISD originally noted or asked:** 2026-11-06: ISD says STARS onboarded to Splunk and repeats 2025 Auditable Events Form request.

**The claim I was supporting in Final Validation:** The STARS implementation description documents log forwarding through existing Splunk agents, and the November 6 ISD note records STARS as onboarded to FNA Splunk for centralized event collection.

**Why I wrote it that way:** The checklist documents Splunk forwarding for certain platform/application events. Mike clarified the underlying AVS platform audit stream is owned by AHS, not by STARS developers. The AU form request was a duplicate of #3 and should not cause a second gap.

**How I'd explain it in the meeting:** I wrote about demonstrated Splunk integration and identified the inherited platform owner. I avoided claiming every vCenter, ESXi or NSX event was forwarded without a source-by-source inventory.

**Important limitation if questioned:** Application and platform log coverage differ. 'Onboarded to Splunk' cannot stand in for a complete inventory of AVS platform audit feeds.

---
### 19. Host Audit Logging

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 10.  
**Application team / source summary:** AU SOP lists required host events; web server access logs and ModSecurity audit logs are described as retained locally and not forwarded to Splunk.

**What ISD originally noted or asked:** 2026-11-06: ISD says Splunk receives logs and repeats the 2025 form request.

**The claim I was supporting in Final Validation:** The STARS Audit and Accountability SOP identifies host and web-server audit categories, including antivirus/malware indicators, network device events, and application requests. The documentation specifies 12-month active and 18-month cold retention for applicable categories. ISD also documents STARS onboarding to FNA Splunk.

**Why I wrote it that way:** The AU SOP describes antivirus, firewall, web and host event types and retention. It also states some Apache activity is recorded locally rather than sent to Splunk. Those local exceptions are explicitly documented, so a blanket 'all host logs forwarded' would misrepresent the evidence.

**How I'd explain it in the meeting:** I kept implemented logging and the local-only caveat in the same finding. I cross-referenced the 2025 Auditable Events Form once because Mike did not want a repeated paperwork deficiency.

**Important limitation if questioned:** Local retention is not a proven requirement violation unless a particular category must be centrally collected under the approved audit matrix.

---
### 20. Database Audit Logging

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 10.  
**Application team / source summary:** Current implementation asserts database logs forwarded to FNA Splunk across INTEG, UAT and Production; other AU SOP sections specify certain Common DB/SQL events are kept locally.

**What ISD originally noted or asked:** 2026-11-06: ISD states Splunk onboarding and repeats 2025 form review.

**The claim I was supporting in Final Validation:** The November 6 ISD validation states that STARS database logs are forwarded to FNA Splunk across Integration (INTEG), User Acceptance Testing (UAT), and Production. This documents centralized collection of database log sources across the identified environments.

**Why I wrote it that way:** The November 6 ISD note states database logs are forwarded to FNA Splunk across INTEG, UAT and Production. The AU SOP also discusses SQL/Common DB queries retained locally. Both statements can be true because forwarding some sources is different from centralizing every SQL event.

**How I'd explain it in the meeting:** I used the named environments and Splunk forwarding because that is concrete operational evidence. I did not erase the locally retained database activity or pretend every query is centrally visible.

**Important limitation if questioned:** Do not treat the Auditable Events Form review as a second database audit failure; do not claim all SQL activity is centrally ingested.

---
### 21. Application Audit Logging

**Where I saw it:** Not separately identifiable in updated 14-page PDF.  
**Application team / source summary:** A distinct Application Audit Logging heading was not found in the updated 14-page scanned export. Application logging appears within other controls, particularly AU SOP and webserver audit material.

**What ISD originally noted or asked:** No separately identifiable new ISD entry in this PDF.

**The claim I was supporting in Final Validation:** The STARS Audit and Accountability SOP describes application-level audit logging through the embedded Tomcat server, including configurable logging levels and audit reports. The documented process also distinguishes records forwarded to FNA Splunk from certain events retained in STARS application tables.

**Why I wrote it that way:** The historical checklist had an Application Audit Logging heading, but the updated 14-page PDF does not show it as a separate row. Related material still describes Tomcat application logging and audit reports. It is legitimate to discuss that underlying capability, but not to invent a current standalone status.

**How I'd explain it in the meeting:** I labeled this entry as a source-reconciliation point so the full historical numbering remained intact. The supporting AU SOP text exists, but the latest worksheet snapshot does not provide a dedicated application-team response for this heading.

**Important limitation if questioned:** This is not a paste-ready Final Validation Results row unless the live Excel workbook actually contains the control.

---
### 22. Endpoint Security/AV

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 10.  
**Application team / source summary:** App says RHEL/Windows STARS servers have Tanium and MDATP/MDE. No per-guest MDE sensor coverage is shown.

**What ISD originally noted or asked:** 2026-11-06: ISD proposes Fully Implemented based on CPOC Tanium and app-team MDE statement.

**The claim I was supporting in Final Validation:** The STARS implementation description documents centrally managed endpoint protection on Windows and RHEL servers, including Tanium and Microsoft Defender security capabilities. The November 6 ISD record also confirms that STARS assets are onboarded to CPOC Tanium and records the application team's statement that Microsoft Defender for Endpoint is installed.

**Why I wrote it that way:** The implementation and ISD statements identify Tanium and Microsoft Defender/MDATP for STARS guest servers. That is concrete endpoint protection, but Mike specifically asked for Windows VM-to-MDE coverage reconciliation rather than accepting a general 'installed' claim.

**How I'd explain it in the meeting:** I gave credit for identified endpoint tools while avoiding an unsupported claim that every Windows VM has a healthy MDE sensor. This is why the final result separates control implementation from completeness of inventory coverage.

**Important limitation if questioned:** No specific unprotected host was demonstrated in the PDF, and no full host-by-host MDE reconciliation is shown.

---
### 23. Storage Security

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 10-11.  
**Application team / source summary:** Implementation narrative discusses event monitoring rather than storage controls. ISD notes lack of AVS asset access and asks about Azure Storage accounts.

**What ISD originally noted or asked:** 2026-11-06: App Team requested updated storage description and whether storage accounts are public.

**The claim I was supporting in Final Validation:** STARS operates on FNA Azure VMware Solution (AVS) virtual machines. The implementation documentation provided for this item does not identify an Azure-native Storage Account used by the application; instead, it describes auditing and shared infrastructure services.

**Why I wrote it that way:** The item is framed as Storage Security, but the app description mostly discusses audit logging. Mike's reviewer feedback says STARS on AVS uses VMware virtualized storage rather than separate Azure Storage Accounts. This changes applicability for Azure-native storage requirements, not for all stored data.

**How I'd explain it in the meeting:** I did not mark the entire broad storage-security function Not Applicable. AVS datastores, SQL storage and backups still need safeguards even where Azure Storage Account controls are inapplicable.

**Important limitation if questioned:** The source does not provide a complete AVS/vSAN/storage-policy audit, and absence of Azure Storage Accounts is not evidence of unprotected data.

---
### 24. Database Security

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 11.  
**Application team / source summary:** AU SOP describes detailed SQL events and Common DB login/version tables not all sent to Splunk, plus restrictions on SQL administrators.

**What ISD originally noted or asked:** 2026-11-06: ISD asks updated database security description and confirmation of data-at-rest and CMK for PII.

**The claim I was supporting in Final Validation:** The STARS documentation identifies SQL Server database resources and describes protections for database access and activity, including privileged database administration controls, application-access restrictions, and database audit records. The Audit and Accountability SOP specifies that certain detailed database events are retained locally rather than forwarded to FNA Splunk.

**Why I wrote it that way:** The AU SOP describes database privileges, SQL/Common DB events and local log retention. The separate July STIG snapshot includes SQL Server 2022 findings, giving actual database-host security evidence. This supports identifying controls and scanner coverage, without knowing current remediation status.

**How I'd explain it in the meeting:** I connected the database security question to SQL Server access controls and real scan findings, instead of repeating the unrelated request for a generic description. The CMK/PII issue is a different layer.

**Important limitation if questioned:** The record does not show that every SQL STIG finding was fixed, or that all TDE/CMK configurations were verified.

---
### 25. Limiting Public Access

**Where I saw it:** Updated `Scanned Documents.pdf`, page(s) 11.  
**Application team / source summary:** Implementation text is about Tomcat/Splunk audit, not public resource inventory.

**What ISD originally noted or asked:** 2026-11-06: ISD asks which resources have public access and why.

**The claim I was supporting in Final Validation:** The STARS architecture includes externally accessible application components supporting authorized business functions, including OSA and ORA. The implementation narrative for this control discusses application audit logging rather than identifying the currently exposed resources and network access restrictions.

**Why I wrote it that way:** STARS has publicly accessible OSA and ORA functions by design. The source row mainly copies audit-log narrative and does not list all exposed resources. Mike directed using Tenable public-exposure inventory and approved business routes, not treating all public access as a weakness.

**How I'd explain it in the meeting:** I wrote that authorized web endpoints are expected and no specific unintended exposure was identified in the reviewed PDF. Public accessibility is not the same thing as unauthenticated access to a backend database.

**Important limitation if questioned:** No exhaustive Tenable exposure inventory or application firewall rule trace appears in that row; do not assert all exposed services are approved.

---
