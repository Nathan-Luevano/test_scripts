# STARS Security Engineering Checklist: Final Validation, Controls 1-50

**Prepared:** November 19, 2026  
**System:** STARS, currently hosted on FNA Azure VMware Solution (AVS)  
**Scope:** Paste-ready **Final Validation Results** for the forty-eight identifiable controls and two source-reconciliation entries from the historical 50-item sequence.  
**Basis:** The updated peer-reviewed 14-page STARS checklist and the November 10 reviewer feedback, together with the user's confirmation that **STARS TLS 1.2 was verified**.  
**Review status:** Draft wording for ISD reviewer approval; no claim of access to live Azure, AVS, ICAM, Splunk, Tenable, or application-team response systems.

> **Important:** The source PDF contains application-team implementation descriptions and ISD's original annual Action Required questions. An unanswered follow-up is an evidence/process fact, **not automatically proof of a missing security control**. The final-validation wording below is based on the existing record and should not be represented as independently verified beyond the evidence identified. Where a no-response statement is needed, verify the applicable Technical Party POC Updates cell.

## Control-by-control final validation text

**Source boundary:** Controls 41–48 have direct counterparts in the updated PDF (pages 13–14). Historical controls 49–50 do **not** appear separately in that updated source, so their sections below are source-reconciliation notes, not validated Excel entries.

### 1. Complete Inventory

**PDF reference:** Current STARS PDF, page 1  
**Application team's implementation description:** STARS is hosted in FNA AVS. Hardware/VM information is referenced in the Contingency Plan and SSP, while the software inventory is referenced in column O. The team also identifies STARS subsystems and management tools.

**Initial Validation / Action Required:** Infrastructure Team to review the inventory in Additional Evidence and provide updates.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The application team documented STARS application components and FNA AVS hosting, with virtual-machine inventory information referenced in the Contingency Plan and SSP and the software inventory referenced in the supporting spreadsheet.

The existing documentation supports the system inventory requirement. No specific missing asset was identified in the reviewed materials. The additional infrastructure inventory review requested during the annual update was not evidenced in the supplied PDF.

**Assessment and rationale:** Do not identify an inventory implementation gap solely because the additional review was not documented. The actual inventory references support the control, although they have not been independently reconciled against the live AVS environment.

---

### 2. Network Architecture

**PDF reference:** Current STARS PDF, page 1  
**Application team's implementation description:** Virtual machines and architecture are documented in the Contingency Plan, Section 2.1, and SSP, Section 9.

**Initial Validation / Action Required:** Review the Network Architecture Diagram in Additional Evidence.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The application team identified existing network and virtual-machine architecture documentation within the STARS SSP and Contingency Plan.

STARS is currently hosted within FNA AVS. References to the previous DISC hosting environment should be updated to reflect the current architecture. The reviewed documentation establishes that architecture information exists; however, the annual review materials did not establish that the diagrams were updated following the migration.

No specific missing network security control was demonstrated by this documentation discrepancy.

**Assessment and rationale:** Treat the outdated hosting references as a documentation issue. Do not conclude that network security is absent.

---

### 3. Auditable Events Form

**PDF reference:** Current STARS PDF, pages 1-6  
**Application team's implementation description:** The STARS Audit and Accountability SOP, Appendix A, contains extensive event categories, implementation statuses, and retention periods. The documentation also identifies some events not implemented or maintained locally rather than forwarded to Splunk.

**Initial Validation / Action Required:** Review the Auditable Events Form completed in 2025 and identify changes.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS maintains an Auditable Events Form within the Audit and Accountability SOP, Appendix A, documenting auditable event categories, applicability, and retention requirements.

The documentation identifies 12-month active and 18-month cold-storage retention for applicable event categories. It also identifies certain events as not implemented or retained locally, including some Apache web-server and database audit activity not forwarded to Splunk.

The application team's additional review of the 2025 Auditable Events Form was not documented in the supplied annual review materials. This issue is recorded under Auditable Events Form and will not be duplicated as a separate finding across related logging and monitoring controls unless an independent deficiency is established.

**Assessment and rationale:** This is the control to capture the outstanding Auditable Events review. The explicit event-coverage limitations are factual, but distinguish them from failures to collect events that are actually required.

---

### 4. Data Flow Diagrams

**PDF reference:** Current STARS PDF, page 2  
**Application team's implementation description:** SSP Section 9 contains two system flow diagrams describing STARS components, OSA/ORA external interfaces, providers, and information flows, including REST/HTTPS communication.

**Initial Validation / Action Required:** Review the Data Flow Diagram in Additional Evidence.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS SSP, Section 9, documents two system flow diagrams identifying application components, external interfaces, data exchanges, and associated communication paths.

These diagrams include STARS, OSA, ORA, and applicable REST/HTTPS interfaces. The application team's existing documentation supports the data-flow diagram requirement.

The annual request for confirmation of diagram updates does not, by itself, establish a missing data-flow control. No specific deficiency in the documented data-flow coverage was identified from the reviewed materials.

**Assessment and rationale:** Support closing using existing documentation unless the diagram itself identifies an actual incorrect or missing flow.

---

### 5. Network Segmentation

**PDF reference:** Current STARS PDF, page 2  
**Application team's implementation description:** Describes network segmentation, DMZ boundaries, and controls using older DISC infrastructure references.

**Initial Validation / Action Required:** Confirm STARS is hosted in FNA AVS and update the description.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS is hosted within FNA AVS. Network segmentation is an inherited infrastructure responsibility managed through the applicable AHS/AVS network security controls.

The application documentation describes network boundary protections, including segmentation and DMZ architecture, but contains historical references to DISC hosting.

These references require documentation correction to reflect the current FNA AVS environment. The outdated implementation description does not establish that network segmentation is absent or ineffective.

**Assessment and rationale:** Follow the reviewer direction and attribute infrastructure controls to AHS. This is not automatically an application-team implementation gap.

---

### 6. Use of GFE for Application Development

**PDF reference:** Current STARS PDF, page 2  
**Application team's implementation description:** The implementation description discusses historical infrastructure hosting and encryption, but does not directly establish whether developers use Government-Furnished Equipment.

**Initial Validation / Action Required:** Confirm GFE use for STARS development and maintenance.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The implementation description references STARS hosting and security protections but does not directly address the use of Government-Furnished Equipment for application development and maintenance.

The reviewed annual update materials do not substantiate compliance with the GFE requirement. However, no evidence was provided demonstrating the use of unauthorized or non-GFE devices.

The control could not be independently substantiated from the available application response. No confirmed GFE policy violation was identified.

**Assessment and rationale:** Evidence limitation, not a confirmed failure. Do not assert developers are using unauthorized devices.

---

### 7. Change Control Board

**PDF reference:** Current STARS PDF, page 3  
**Application team's implementation description:** STARS routinely submits changes through the applicable CCB process.

**Initial Validation / Action Required:** Existing ISD validation references change request CR#202610151601, approved October 22, 2026.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS follows the established Change Control Board process for applicable system and application changes.

The existing ISD validation identifies approved change request CR#202610151601, dated October 22, 2026, supporting implementation of formal change control procedures.

The documented change approval supports the Fully Implemented determination. No additional change-control deficiency was identified in the reviewed materials.

**Assessment and rationale:** Fully Implemented is supportable assuming the referenced CCB approval is accepted review evidence. No additional application-team question is necessary absent a mismatch.

---

### 8. Encryption in Transit

**PDF reference:** Current STARS PDF, page 3  
**Application team's implementation description:** TLS 1.2 or greater is enforced on web servers supporting STARS, OSA, and ORA.

**Initial Validation / Action Required:** Confirm whether TLS 1.2 or TLS 1.3 is implemented and provide an estimated timeline if TLS 1.3 is not enabled.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD verified that STARS utilizes TLS 1.2 for encryption in transit, consistent with the application team's documented web-server configuration.

TLS 1.2 provides encrypted communications and remains a permitted protocol under NIST SP 800-52 Rev. 2. The standard also requires federal agency support for TLS 1.3.

The completed verification establishes TLS 1.2 usage but does not demonstrate whether TLS 1.3 is supported or unavailable across all applicable STARS endpoints. No conclusion that TLS 1.3 is disabled is made based solely on the observed TLS 1.2 connection.

**Assessment and rationale:** Close the statement of what was actually verified without asserting TLS 1.3 is disabled. The support requirement and allowed TLS 1.2 sessions are distinct.

---

### 9. Encryption at Rest

**PDF reference:** Current STARS PDF, page 3  
**Application team's implementation description:** Field-level encryption is implemented for PII such as SSNs and dates of birth. The response also states VM-level encryption was not enforced and the team was working with ICB on implementation options.

**Initial Validation / Action Required:** Provide an estimated timeframe for encryption of all applicable data at rest.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The application team documented field-level encryption for sensitive STARS information, including Social Security numbers and dates of birth.

The implementation description also states that VM-level encryption was not enforced at the time of the application team's response and that implementation options were being reviewed with ICB.

This establishes implemented protections for certain sensitive data but does not substantiate complete encryption coverage at all required layers. The current FNA AVS platform provides a separate datastore encryption capability that is not addressed in the application team's VM-level encryption statement.

The documented VM-level limitation remains part of the final control assessment; it should not be interpreted as evidence that all STARS data is unencrypted.

**Assessment and rationale:** The app team explicitly identified a VM-level limitation. AVS vSAN datastore encryption is a separate platform feature and should not be conflated with application-level VM, database, or PII encryption.

---

### 10. PKI Management

**PDF reference:** Current STARS PDF, page 4  
**Application team's implementation description:** Discusses historical hosting and several development/security tools but does not establish which cryptographic keys are used for sensitive data or who manages them.

**Initial Validation / Action Required:** Confirm whether PII is encrypted using USDA-managed Customer-Managed Keys (CMKs).

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS processes sensitive information, and the supporting SSP and PIA describe encryption protections for applicable PII.

However, the implementation description does not identify the cryptographic key-management architecture, establish the use of USDA-managed Customer-Managed Keys, or explain which party manages the applicable encryption keys.

The reviewed evidence supports the existence of encryption controls but does not substantiate compliance with the specific customer-managed key requirement. This is a limitation in the documented key-management evidence, not proof that encryption or key management is absent.

**Assessment and rationale:** Do not confuse encryption with customer-managed keys. Record the evidence limitation without asserting that the system has no encryption or key management.

---

### 11. VM/Server Hardening

**PDF reference:** Current STARS PDF, page 8  
**Application team's implementation description:** The SSP describes centrally updated antivirus protection. STARS also identifies Tanium, OWASP CRS, and antivirus protections. The July 23, 2026 STIG/compliance scan includes findings affecting SQL Server 2022, Windows Server 2016/2019/2022, MongoDB 8.x, RHEL 8 and Apache HTTP Server 2.4.

**Initial Validation / Action Required:** November 9 ISD request: Address applicable open findings and document the risk and justification for any findings where remediation might break application functionality.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation documentation describes centrally managed antivirus protections and security controls for hosted servers. ISD obtained STIG compliance scan results dated July 23, 2026, identifying High- and Medium-severity configuration findings affecting SQL Server 2022, Windows Server, RHEL, MongoDB, and Apache components.

The results document that security baseline assessments were performed and identify actionable items for the STARS environment. ISD requested remediation of applicable open findings or documented risk justification for exceptions. The reviewed annual materials do not establish which July findings were subsequently remediated, remain open, or received approved exceptions.

The presence of scan findings does not alone establish that hardening is absent, or that every finding is overdue. Any final deficiency should be tied to a specific applicable configuration requirement and current unmitigated finding rather than the aggregate historical counts.

**Assessment and rationale:** Hardening and STIG assessment activity are documented. The July scan contains actual findings, but the PDF alone cannot establish current unresolved or overdue violations. Use the current Tenable/Tanium disposition, rather than treating old totals as live issues.

---

### 12. Cloud Platform Hardening

**PDF reference:** Current STARS PDF, page 8  
**Application team's implementation description:** The implementation description largely discusses inherited identity and legacy DISC/CEC hosting/backup controls. The ISD note indicates STARS is within the FNA AVS Azure subscription and references Microsoft Defender for Cloud, but ISD lacks subscription access.

**Initial Validation / Action Required:** October 28 ISD request: Confirm whether CIS 1.3.0 and ASC Default have been implemented for STARS.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS currently operates within FNA Azure VMware Solution (AVS). Per the ISD reviewer's clarification, cloud-platform hardening is an inherited AHS/AVS infrastructure responsibility rather than a control independently administered by the STARS application team.

The implementation record identifies enterprise platform protections and references Microsoft Defender for Cloud, while the original ISD observation notes that direct AVS subscription visibility was not available to the reviewers. The application documentation does not itself demonstrate the effective AVS hardening baseline or the applicability of the previously requested CIS 1.3.0/ASC Default configurations.

This control is assessed as an inherited infrastructure function under AHS ownership. The reviewed materials do not identify a specific confirmed AVS baseline misconfiguration. Guest operating system and application hardening are evaluated separately under their respective controls.

**Assessment and rationale:** Record inheritance and the limit of the available AHS evidence. Do not call the STARS application team noncompliant simply because ISD cannot see its AVS subscription, and do not assert the benchmark was independently verified.

---

### 13. Cloud Service Offerings

**PDF reference:** Current STARS PDF, pages 8–9  
**Application team's implementation description:** The description discusses CEC/enterprise authentication, STARS application roles, historical infrastructure arrangements and connections. It does not provide a definitive list of additional cloud-service offerings. Other checklist content identifies FNA AVS as the current hosting environment.

**Initial Validation / Action Required:** October 28 ISD request: Identify any additional cloud service offerings used by STARS other than Azure.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The current STARS checklist identifies FNA Azure VMware Solution (AVS) as the hosting environment for the application. The submitted implementation narrative also describes enterprise identity, access controls, and supporting infrastructure relationships.

The reviewed response does not identify any additional cloud-service offerings outside the documented Azure environment. The source PDF does not contain a separate answer to ISD's October 28 request for a complete list of other cloud offerings.

No unapproved cloud service or unauthorized external offering was identified in the reviewed evidence. The absence of an additional inventory response is documented as a limitation of the annual update, not as evidence of unauthorized cloud-service use.

**Assessment and rationale:** Document the known AVS environment and the unanswered or unsubstantiated inventory scope without assuming another service exists or claiming that every external service was independently inventoried.

---

### 14. Firewall/IDS/IPS

**PDF reference:** Current STARS PDF, page 9  
**Application team's implementation description:** The SSP and STARS ISCM Plan describe perimeter firewalls, IDS, a DMZ and Cisco ASA controls. These descriptions include historical DISC/FNS network boundaries. The same narrative states the STARS Development, Integration, Demo, UAT and Production environments are hosted on AVS.

**Initial Validation / Action Required:** October 29 ISD request: Confirm current FNA AVS hosting and provide an updated implementation description reflecting that environment.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS SSP and security documentation describe perimeter firewall, DMZ, and intrusion detection protections, including historical Cisco ASA and agency network boundary controls. The implementation narrative also identifies FNA AVS as the current hosting environment for STARS application environments.

Per the ISD reviewer's direction, firewall and IDS/IPS controls associated with the FNA AVS infrastructure are inherited from the AHS/AVS platform and network security owners. Historical DISC references in the application description do not establish the present AVS configuration and should be distinguished from the inherited current controls.

The reviewed documentation supports the existence of enterprise network boundary protections and does not identify a specific missing firewall or IDS/IPS function. It does not independently demonstrate the effective current AVS network rule set or monitoring scope.

**Assessment and rationale:** Attribute the infrastructure implementation to AHS/AVS. Do not invent an absent firewall because the SSP is older, but do not represent historical Cisco ASA descriptions as a verified current AVS topology.

---

### 15. Web Application Firewall

**PDF reference:** Current STARS PDF, pages 9–10  
**Application team's implementation description:** The SSP documents Cisco ASA and perimeter firewalls. The Audit and Accountability SOP separately references Apache HTTP Server ModSecurity audit logging. The reviewer identified Apache ModSecurity as the likely STARS WAF implementation.

**Initial Validation / Action Required:** October 29 ISD request: Clarify whether a WAF is implemented for STARS and describe the WAF solution and its implementation.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS documentation identifies perimeter protections, including Cisco ASA firewalls, and separately references Apache ModSecurity audit logging on the web servers. ISD's current understanding, consistent with the November 10 reviewer feedback, is that Apache HTTP Server with ModSecurity provides the STARS web application firewall capability.

The available records therefore identify an application-layer WAF mechanism in addition to the traditional network firewalls. The documentation does not establish the effective ModSecurity enforcement mode, active rules, or complete STARS, OSA and ORA application-route coverage. The reviewed PDF does not contain a separate response to ISD's October 29 WAF implementation inquiry.

No specific unprotected application endpoint was demonstrated in the available evidence. The absence of a separate Azure-managed WAF resource or a detailed application-team confirmation is not, by itself, proof that a WAF is missing.

**Assessment and rationale:** Use the Apache ModSecurity references as the relevant WAF evidence, not Cisco ASA alone. Do not claim Prevention/blocking or universal route coverage from audit logs only, and do not declare a confirmed WAF absence.

---

### 16. Least Privilege for IAM

**PDF reference:** Current STARS PDF, page 9  
**Application team's implementation description:** The application team describes roles composed of only the permissions necessary for assigned actions. View and update rights are separate, and sensitive PII such as SSNs requires additional role-based permissions.

**Initial Validation / Action Required:** The November 5 ISD note proposed Fully Implemented, citing OCIO ICAM/eAuthentication; no separate Action Required was visible for this item.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation description documents a role-based access model designed around least privilege. Application activities are controlled by assigned roles, view and update permissions are separated, and access to sensitive PII requires additional permissions based on individual user responsibilities.

The documented permission structure directly supports the least-privilege control objective. Enterprise OCIO ICAM/eAuthentication provides supporting identity services, while the STARS application role model governs the actions each authenticated user may perform.

The application team's description and existing access-control documentation support a Fully Implemented determination for the documented STARS application role model. No specific excessive-permission assignment was identified in the reviewed materials.

**Assessment and rationale:** Positive implementation evidence directly matches the requirement. Cite the differentiated view/update/PII roles instead of relying solely on the presence of ICAM. The assessment is based on documented design, not a live entitlement sample.

---

### 17. SSO for Cloud Access (P Accounts)

**PDF reference:** Current STARS PDF, page 10  
**Application team's implementation description:** The implementation-description text addresses Tenable vulnerability scanning and remediation rather than cloud sign-in. The November 6 ISD note states users must log in through eAuthentication to access the AVS Azure subscription and that STARS uses OCIO ICAM/eAuth services.

**Initial Validation / Action Required:** The November 6 ISD note proposed Fully Implemented based on eAuth access; no distinct new Action Required question is visible for this item.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The existing ISD validation identifies enterprise eAuthentication as the sign-in method for access to the FNA AVS Azure subscription and documents STARS use of OCIO ICAM/eAuthentication services.

This describes centrally managed enterprise authentication for the cloud access in scope and supports the SSO implementation described by ISD. The accompanying application-team implementation paragraph addresses Tenable vulnerability scanning rather than authentication and does not add relevant SSO evidence.

No separate P-account authentication bypass was identified in the reviewed record. The available evidence supports the documented enterprise sign-in mechanism, without independently demonstrating every privileged account or emergency-access exception.

**Assessment and rationale:** Use the existing ISD eAuth statement, not the unrelated Tenable narrative. Support the SSO control on the documented enterprise mechanism without claiming full privileged-account inventory verification.

---

### 18. Platform Audit Logging

**PDF reference:** Current STARS PDF, page 10  
**Application team's implementation description:** The STARS narrative states that application audit logs associated with OSA/ORA deployment are connected to Splunk forwarder agents. The November 6 ISD note states STARS is onboarded to Splunk and repeats the 2025 Auditable Events Form review request.

**Initial Validation / Action Required:** November 6 ISD Action Required: Review the 2025 Auditable Events Form and advise of updates.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation description documents log forwarding through existing Splunk agents, and the November 6 ISD note records STARS as onboarded to FNA Splunk for centralized event collection.

Per the November 10 reviewer feedback, audit logging for the underlying FNA AVS platform is an inherited AHS/AVS infrastructure responsibility. Application audit forwarding and AVS platform auditing are related but separate functions; the available documentation does not provide a source-by-source inventory of vCenter, ESXi, NSX, vSAN, or other platform event feeds.

The 2025 Auditable Events Form update is addressed once under control #3. No separate platform logging failure was identified in the reviewed materials solely because that form was not reconfirmed during the annual update.

**Assessment and rationale:** Credit actual Splunk forwarding and the AHS inherited owner; avoid stating all VMware platform log sources are verified. Reference the form once, not an extra Partial finding here.

---

### 19. Host Audit Logging

**PDF reference:** Current STARS PDF, page 10  
**Application team's implementation description:** The AU SOP identifies host, antivirus, firewall and web event categories and retention periods, including 12 months active and 18 months cold for specified categories. It states some Apache SSL access requests are logged locally rather than forwarded to Splunk and references ModSecurity audit logs for triggered requests. ISD notes STARS is onboarded to Splunk.

**Initial Validation / Action Required:** November 6 ISD Action Required: Have the application team review the 2025 Auditable Events Form and advise of updates.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS Audit and Accountability SOP identifies host and web-server audit categories, including antivirus/malware indicators, network device events, and application requests. The documentation specifies 12-month active and 18-month cold retention for applicable categories. ISD also documents STARS onboarding to FNA Splunk.

The SOP distinguishes forwarded events from some locally retained Apache web-server logs, including SSL access activity and ModSecurity audit records generated by triggered requests. Therefore, the available evidence supports implemented host/application logging but does not establish that every recorded web-server event is centrally forwarded.

The 2025 Auditable Events Form review is documented under control #3 and is not repeated here as a separate deficiency. The reviewed evidence does not independently establish that the locally retained events violate an applicable centralized-collection requirement.

**Assessment and rationale:** Do not replace the source's local-log exceptions with a blanket 'Splunk receives all logs' statement. The existing event catalog and log collection support implementation; classify a true deficiency only if a required category is demonstrably missing.

---

### 20. Database Audit Logging

**PDF reference:** Current STARS PDF, pages 10–11  
**Application team's implementation description:** The November 6 ISD note states database logs are forwarded to FNA Splunk for INTEG, UAT and Production. The AU SOP also describes detailed SQL/Common DB queries, logins and application-database activity, some of which are retained locally rather than forwarded or reviewed by Splunk.

**Initial Validation / Action Required:** November 6 ISD Action Required: Review the 2025 Auditable Events Form and advise of updates.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The November 6 ISD validation states that STARS database logs are forwarded to FNA Splunk across Integration (INTEG), User Acceptance Testing (UAT), and Production. This documents centralized collection of database log sources across the identified environments.

The Audit and Accountability SOP also describes more detailed SQL/Common DB and application-database events that may remain in local databases or logs rather than being forwarded to Splunk. These source-specific limitations should not be obscured by an unqualified statement that every database event is centrally ingested.

The 2025 Auditable Events Form review is addressed under control #3. The reviewed materials establish database log forwarding but do not, by themselves, demonstrate that any locally retained category fails an applicable database-auditing requirement.

**Assessment and rationale:** Support the documented database-log collection across all three named environments, distinguish local-only detail, and avoid duplicating the Auditable Events Form gap.

---

### 21. Application Audit Logging

**PDF reference:** Not separately listed as a control in the current 14-page PDF; related application-event descriptions appear on pages 10–11  
**Application team's implementation description:** Although the updated export does not display a distinct Application Audit Logging item, the Audit and Accountability SOP is quoted elsewhere. It documents embedded Tomcat application logs with configurable INFO, WARN, ERROR, TRACE and DEBUG levels, audit reporting, and some activity stored in application tables rather than sent to Splunk.

**Initial Validation / Action Required:** No separately identifiable November ISD Action Required statement for a standalone Application Audit Logging row is visible in this updated PDF. The 2025 Auditable Events Form request is recorded under the dedicated Auditable Events control.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS Audit and Accountability SOP describes application-level audit logging through the embedded Tomcat server, including configurable logging levels and audit reports. The documented process also distinguishes records forwarded to FNA Splunk from certain events retained in STARS application tables.

This evidence supports the existence of application audit logging. The updated annual checklist PDF does not separately display an Application Audit Logging control or an individual response for that heading; therefore, no independent final implementation determination is attributed to a nonexistent or unlocated current row.

The review of the 2025 Auditable Events Form is recorded once under control #3. No separate application-logging implementation failure was established merely from that outstanding form review.

**Assessment and rationale:** This is a historical control reference, not a confirmed current Excel row. If the live workbook contains it, use this existing AU SOP evidence and align with its actual requirement; otherwise do not invent a new checklist cell or final status.

---

### 22. Endpoint Security/AV

**PDF reference:** Current STARS PDF, page 10  
**Application team's implementation description:** The implementation description states that STARS RHEL and Windows servers have Tanium and Microsoft Defender Advanced Threat Protection (MDATP) installed for antivirus and security protection. The November 6 ISD note states that STARS assets are onboarded to CPOC Tanium and the team reported Microsoft Defender for Endpoint (MDE) installed.

**Initial Validation / Action Required:** The initial ISD statement proposed Fully Implemented based on the reported endpoint products. The November 10 reviewer asked SecEng, including UV, to reconcile all STARS Windows VMs with MDE onboarding and note missing hosts in Additional Evidence.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation description documents centrally managed endpoint protection on Windows and RHEL servers, including Tanium and Microsoft Defender security capabilities. The November 6 ISD record also confirms that STARS assets are onboarded to CPOC Tanium and records the application team's statement that Microsoft Defender for Endpoint is installed.

These records support implementation of endpoint security capabilities for STARS servers. The submitted annual documentation does not contain a host-by-host reconciliation establishing that every in-scope Windows virtual machine has a healthy, onboarded MDE sensor. No specific unprotected STARS Windows VM was identified in the provided materials.

The November 10 reviewer directed SecEng to validate MDE coverage against the current Windows VM inventory and place any actual missing assets in Additional Evidence. The lack of that inventory comparison in the PDF is not, by itself, evidence that a required VM is unprotected.

**Assessment and rationale:** Existing endpoint tooling supports the control; do not assert full Windows VM enrollment or a missing device without the MDE-to-vCenter reconciliation. SecEng/UV is the internal evidence owner, not another broad application-team question.

---

### 23. Storage Security

**PDF reference:** Current STARS PDF, pages 10–11  
**Application team's implementation description:** The app team's description primarily addresses the AU SOP and monitoring of host/platform events, rather than identifying separate storage-account configurations. The November 6 ISD note says the reviewers have no STARS resource access in the AVS Azure subscription.

**Initial Validation / Action Required:** November 6 ISD requested an updated implementation description and asked whether all storage accounts are publicly accessible and, if so, why. The reviewer later advised STARS is likely not using Azure-native Storage Accounts because it runs on AVS VMs.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS operates on FNA Azure VMware Solution (AVS) virtual machines. The implementation documentation provided for this item does not identify an Azure-native Storage Account used by the application; instead, it describes auditing and shared infrastructure services.

The November 10 reviewer noted that STARS is not understood to use separate Azure-native Storage Accounts. Therefore, requirements specific to such accounts may be Not Applicable if those services are not within the STARS assessed boundary. However, the checklist's broader storage protection requirement still encompasses applicable AVS datastore, virtual machine, SQL Server, and backup safeguards.

The reviewed materials do not identify an insecure public Storage Account or another specific unprotected storage resource. They also do not independently establish every AVS/SQL storage security configuration. A service-specific Not Applicable finding should not be interpreted as a blanket exemption from storage protections.

**Assessment and rationale:** Do not mark a broad storage-protection control N/A merely because Azure Storage Accounts are not documented. Apply N/A only to inapplicable native storage requirements and recognize AHS/AVS and DBA responsibility for actual storage.

---

### 24. Database Security

**PDF reference:** Current STARS PDF, page 11; related SQL Server 2022 hardening evidence on page 8  
**Application team's implementation description:** The AU SOP references database activity such as access, searches, reports and query logging, with some Common DB or local SQL activity not centrally forwarded to Splunk. The source also identifies access controls on database administrators and the existence of SQL Server 2022 STIG findings.

**Initial Validation / Action Required:** November 6 ISD requested an updated database security description and clarification of data-at-rest encryption and USDA-managed Customer-Managed Keys for PII. The reviewer directed ISD to use Tanium and Tenable SQL Server results for database host security findings.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS documentation identifies SQL Server database resources and describes protections for database access and activity, including privileged database administration controls, application-access restrictions, and database audit records. The Audit and Accountability SOP specifies that certain detailed database events are retained locally rather than forwarded to FNA Splunk.

The July 23, 2026 VM/Server Hardening results include SQL Server 2022 configuration findings. This demonstrates that SQL Server resources were included in security baseline testing, but the historical results do not independently establish which findings remain open, have been remediated, or are covered by accepted exceptions.

The available record supports the existence of database security controls and identifies specific issues for technical disposition. It does not substantiate complete SQL encryption/key-management coverage or an absence of all SQL vulnerabilities. No separate database-security implementation failure is inferred solely from the application's lack of an additional annual response.

**Assessment and rationale:** Use the actual SQL Server 2022 Tenable/Tanium findings and the AU SOP, rather than a generic request to prove databases exist. Treat locally stored SQL events and CMK ownership as distinct control questions, not automatic missing database controls.

---

### 25. Limiting Public Access

**PDF reference:** Current STARS PDF, page 11  
**Application team's implementation description:** The application implementation text describes audit logging, including Tomcat application logs and Splunk review, but does not provide a public exposure/resource inventory. Elsewhere the SSP describes externally accessible STARS OSA/ORA components.

**Initial Validation / Action Required:** November 6 ISD asked which resources have public access enabled and for the technical/business justification. The November 10 reviewer directed ISD to compare Tenable public exposure results with approved public STARS Production entry points.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS architecture includes externally accessible application components supporting authorized business functions, including OSA and ORA. The implementation narrative for this control discusses application audit logging rather than identifying the currently exposed resources and network access restrictions.

Authorized public application endpoints do not, by themselves, constitute a Limiting Public Access deficiency. The reviewed PDF does not identify a specific backend database, management interface, or other STARS asset that is unintentionally accessible from the internet.

Accordingly, no confirmed unauthorized public-exposure finding is established by the available annual review documentation. The source does not independently demonstrate that every publicly reachable endpoint in the Tenable inventory is approved and appropriately restricted.

**Assessment and rationale:** Do not fail the control because public web applications exist. Record confirmed exposure findings only when a Tenable asset and the approved architecture show an unintended or insufficiently restricted endpoint.

---

### 26. Web Application Scanning

**PDF reference:** Current STARS PDF, page 11; November 6 scan summary on page 13  
**Application team's implementation description:** The November 6 ISD note says STARS-UAT is onboarded to Invicti. The scan summary identifies STARS ORA-UAT on November 1, STARS-UAT on October 29, and STARS OSAWEB-UAT on October 22, 2026, each with zero reported vulnerabilities.

**Initial Validation / Action Required:** The November 6 ISD note proposed Fully Implemented based on the documented Invicti UAT onboarding. No distinct subsequent app-team Action Required request is visible in this control.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD documented that STARS UAT web applications are onboarded to Invicti for web application vulnerability scanning. The reviewed results include STARS ORA-UAT scanned on November 1, 2026, STARS-UAT on October 29, 2026, and STARS OSAWEB-UAT on October 22, 2026. Each of these individual scans reported zero vulnerabilities at the time of execution.

The dated Invicti results directly substantiate web application scanning for the three listed UAT targets and support the documented scanning implementation. Zero findings in these reports do not imply that the applications have no vulnerabilities under all configurations.

The supplied results do not separately show Production web scan coverage; however, they also do not demonstrate that a required Production scan was missed. No specific web-scanning implementation gap was established from the reviewed evidence.

**Assessment and rationale:** Support implemented Invicti scanning on actual dated UAT evidence. Do not silently expand the three results to all environments, but also do not invent a missing Prod scan or downgrade solely for absent confirmation.

---

### 27. Operating System Vulnerability Scanning

**PDF reference:** Current STARS PDF, page 11; related hardening scan results on page 8 and vulnerability totals on page 13  
**Application team's implementation description:** The control narrative principally discusses Splunk log reporting. The November 6 ISD note instead records that STARS is onboarded to Tenable Nessus. The broader scanned checklist also contains July 23 STIG/compliance results and a November 6 Nessus vulnerability summary.

**Initial Validation / Action Required:** The November 6 ISD note proposed Fully Implemented because STARS is onboarded to Tenable Nessus. No separate subsequent Action Required question is visible for this item.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS is documented as onboarded to the enterprise Tenable Nessus vulnerability scanning program. The annual checklist includes July 23, 2026, server baseline/STIG results covering Windows, Linux, SQL Server, and other STARS technologies, as well as a November 6 Nessus report identifying vulnerabilities across the scanned environment.

These dated results provide evidence that system and operating-environment vulnerability scanning is performed, rather than relying solely on a statement that the scanning tool is available. The existence of vulnerabilities in a scan does not itself mean the scanning control is missing.

The reviewed materials do not include a complete reconciliation of all AVS guest VMs against authenticated Nessus scan coverage. No particular unscanned required guest VM was identified in the supplied evidence.

**Assessment and rationale:** Document actual scan execution and tool onboarding. Scanner coverage and finding remediation are distinct concerns; avoid treating reported vulnerabilities as proof that vulnerability scanning itself failed.

---

### 28. Container Scanning

**PDF reference:** Current STARS PDF, pages 10–11  
**Application team's implementation description:** The implementation narrative says containers are not used within core STARS, but also says containers support deployment of OSA and ORA. The November 6 ISD validation proposed Not Applicable because STARS does not utilize containers.

**Initial Validation / Action Required:** No distinct follow-up request is shown for this control. The reported Not Applicable basis is the absence of containers within STARS itself.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation documentation states that containers are not used within the core STARS application. It also states that containers are used to support deployment of the OSA and ORA applications.

The November 6 ISD note proposed a Not Applicable determination based on the absence of containers within STARS. That justification supports Not Applicable only for the core application if OSA/ORA deployment containers are outside the assessed container-scanning scope. The provided source does not establish whether those deployment images or workloads are included within the STARS assessment boundary.

This is a documented scope inconsistency rather than proof that an in-scope container was deployed without required scanning. A blanket Not Applicable conclusion for the entire STARS/OSA/ORA boundary is not substantiated by the submitted description alone.

**Assessment and rationale:** Preserve the source's distinction between STARS core and OSA/ORA deployment. A narrowly scoped N/A may be justified; do not claim no containers exist anywhere, and do not assert an unscanned container without evidence.

---

### 29. Cloud Platform Security Scanning

**PDF reference:** Current STARS PDF, page 11  
**Application team's implementation description:** The implementation narrative cites the Audit and Accountability SOP, Splunk alerting and daily/monthly review procedures rather than cloud baseline scanning. The October 28 ISD entry says STARS is in the AVS Azure subscription and is reported to be scanned through Microsoft Defender for Cloud, while ISD lacks subscription access.

**Initial Validation / Action Required:** October 28 ISD requested confirmation of CIS 1.3.0 and ASC Default implementation. The November 10 reviewer assigned Cloud Platform Security Scanning to AHS as an inherited AVS infrastructure responsibility.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS is hosted in the FNA AVS environment. The October 28 ISD validation states that the AVS subscription is reported to be scanned through Microsoft Defender for Cloud, although direct subscription access was not available to the ISD reviewers.

Per the November 10 reviewer feedback, AVS cloud-platform security scanning is an inherited infrastructure function managed by the AHS/AVS control owner, not independently implemented by the STARS application team. The application description documents related Splunk monitoring but does not itself demonstrate the AVS platform scanning configuration or the named CIS/ASC benchmark settings.

The reviewed materials identify the inherited scanning mechanism and its owner without showing a specific confirmed unscanned AVS platform resource or missing platform scan. No application-team implementation failure is concluded solely from ISD's lack of access to the AVS subscription.

**Assessment and rationale:** Treat AHS inheritance as the platform control boundary; do not confuse Splunk monitoring with security baseline scanning, and do not claim Microsoft Defender for Cloud coverage was independently verified.

---

### 30. Static Application Security Testing

**PDF reference:** Current STARS PDF, pages 11–12; SonarQube results summarized on page 13  
**Application team's implementation description:** The legacy implementation excerpt for this row discusses database backup and contingency documentation, not static analysis. The November 6 ISD note reports STARS source code onboarded to SonarQube. Elsewhere the checklist describes regular SonarQube scans and a November 6 report with seven vulnerabilities and 871 Security Hotspots.

**Initial Validation / Action Required:** The November 6 ISD validation proposed Fully Implemented because the STARS codebase is onboarded to SonarQube. No separate outstanding application-team question is shown for this control.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD documented that the STARS application codebase is onboarded to SonarQube for static application security testing. The annual review includes a SonarQube scan dated November 6, 2026, reporting seven vulnerabilities and 871 Security Hotspots.

The reported scan results provide direct evidence that static code analysis was performed. Security Hotspots are items requiring security review, not automatically confirmed vulnerabilities. The recorded vulnerabilities and hotspot review dispositions should be tracked through the existing Vulnerability Management process rather than treated as proof that SAST is not implemented.

The application-team implementation excerpt discusses backup and contingency arrangements and is not evidence for this specific testing control. The SonarQube onboarding and scan results support implementation of SAST; the source does not independently establish that every STARS repository or production build is subject to an automated security release gate.

**Assessment and rationale:** Use November 6 SonarQube execution to support SAST. Keep tool operation separate from vulnerability remediation and from any unverified CI/CD gate claims.

---

### 31. Code Repository

**PDF reference:** Current STARS PDF, page 12  
**Application team's implementation description:** The application team states that USDA GitHub is used for all source-code repositories and tracks application and database code for STARS, OSA, and ORA.

**Initial Validation / Action Required:** November 6 ISD stated this item would be marked Fully Implemented because the application team confirmed use of FNA GitHub. No separate outstanding Action Required question is shown for this item.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS application team confirmed that USDA/FNA GitHub is used for source-code management, including application and database code for STARS, OSA, and ORA.

The implementation description identifies the code repository service and the application components managed within it, directly addressing the code repository requirement. ISD's November 6 validation also records this application-team confirmation.

The documented use of the approved enterprise repository supports the Fully Implemented determination for the stated repository requirement. No unauthorized code repository or repository-specific control deficiency was identified in the reviewed annual update.

**Assessment and rationale:** The application team directly answered which repository is used. Credit USDA/FNA GitHub, remove the older future-tense wording, and do not invent absent repository protections not requested by this checklist item.

---

### 32. Security Information Event Monitoring

**PDF reference:** Current STARS PDF, page 12  
**Application team's implementation description:** The application-team implementation text cites STARS digital identity assurance (IAL2) and inherited ICAM services, which do not directly describe the SIEM. ISD's November 6 note states that STARS is onboarded to FNA Splunk and Splunk is receiving logs. The updated PDF elsewhere identifies some event types that remain local instead of being forwarded.

**Initial Validation / Action Required:** November 6 ISD requested application-team review of the STARS Auditable Events Form completed in 2025. This request is repeated across multiple audit and monitoring rows.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD documented STARS onboarding to FNA Splunk for centralized security information and event monitoring. The Audit and Accountability SOP describes security event reporting, audit review, and escalation procedures.

These sources support an implemented enterprise SIEM capability for the documented STARS log sources. The broader checklist also identifies certain application and database events that are retained locally rather than forwarded to Splunk; therefore, the available evidence does not support an unrestricted statement that every STARS event is centrally collected.

The application team's requested review of the 2025 Auditable Events Form is recorded once under control #3. No separate SIEM implementation deficiency was established solely from the absence of that additional form confirmation.

**Assessment and rationale:** Use the November 6 Splunk onboarding finding rather than the unrelated identity narrative. Remove the blanket 'receiving all the logs' statement and avoid duplicating the Auditable Events Form issue.

---

### 33. DevSecOps Tools

**PDF reference:** Current STARS PDF, page 12; relevant security-tool descriptions on page 13  
**Application team's implementation description:** The application team states that STARS uses Jenkins-based CI/CD pipelines for code deployment across Integration, UAT, and Production, with development, security, and operations teams involved. Other checklist items identify SonarQube, Invicti, and Tenable for security assessment activities.

**Initial Validation / Action Required:** November 6 ISD asked whether STARS uses DevSecOps tools in addition to Jenkins. No separate answer to that question appears in this row of the supplied PDF.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation description identifies Jenkins as the CI/CD platform used for application code deployments across Integration, UAT, and Production. The application team also documents coordination among development, security, and operations personnel.

The annual checklist separately identifies SonarQube for static code analysis, Invicti for web application scanning, and Tenable for vulnerability scanning. Taken together, these documented capabilities support the use of DevSecOps-related tools throughout the STARS development and operational lifecycle.

ISD's November 6 request for identification of additional DevSecOps tools is not separately answered within this row. The existing tool descriptions establish the named capabilities; they do not independently prove that every security scan is automatically enforced as a Jenkins pipeline gate. No specific missing DevSecOps tool or failed release-control requirement was demonstrated in the reviewed evidence.

**Assessment and rationale:** Answer the existing question using Jenkins, SonarQube, Invicti, and Tenable already named elsewhere. Do not imply Tenable is a SAST scanner or that all of the tools are integrated into Jenkins unless that is documented.

---

### 34. Multi-Factor Authentication

**PDF reference:** Current STARS PDF, page 12; related identity population details on page 13  
**Application team's implementation description:** The implementation description states that MFA is inherited from Enterprise Active Directory, FNS I-GSS, and ICAM Shared Services. The November 6 ISD note proposes Fully Implemented based on OCIO ICAM/eAuthentication. The Access Control SOP elsewhere describes a separate username/password sign-in path for nonbadged contractor investigators.

**Initial Validation / Action Required:** The November 6 ISD note proposed marking the control Fully Implemented. No separate Action Required question for this row is visible in the updated PDF.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS implementation description identifies Multi-Factor Authentication as an inherited enterprise control provided through Enterprise Active Directory, FNS I-GSS, and ICAM Shared Services. ISD's November 6 assessment also records STARS use of OCIO ICAM/eAuthentication.

The documented shared authentication services support the existence of enterprise MFA protections for applicable STARS users. The Access Control SOP separately describes a nonbadged contractor investigator population using eAuthentication credentials without USDA PIV cards and characterizes that path as username/password single-factor access.

The available record supports inherited MFA capabilities but does not, by itself, establish MFA enforcement for every user population or prove that the documented contractor path violates an approved exception or applicable assurance requirement. No specific confirmed MFA bypass outside the documented authentication arrangements was identified in the reviewed materials.

**Assessment and rationale:** Recognize OCIO ICAM/eAuth inheritance, but do not describe all STARS users as phishing-resistant MFA users solely from the shared-service name. Keep the SOP's documented non-PIV path distinct from a proven policy violation.

---

### 35. Password Policy

**PDF reference:** Current STARS PDF, pages 12–13  
**Application team's implementation description:** The STARS Access Control SOP documents IAL2/AAL2 identity assurance and authentication requirements. The implementation material also describes password controls inherited through FNS I-GSS and Enterprise Active Directory, including Group Policy-based minimum length and complexity provisions. A nonbadged contractor eAuthentication username/password path is separately described.

**Initial Validation / Action Required:** November 6 ISD wrote that this item would be marked Fully Implemented because STARS uses OCIO ICAM/eAuthentication services. The reviewer directed that 'will be marked' wording be rewritten as a completed, evidence-specific observation.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS uses OCIO ICAM/eAuthentication and inherits applicable enterprise password-management controls. The STARS Access Control SOP documents identity-assurance requirements, while the related FNS I-GSS implementation description identifies Enterprise Active Directory Group Policy enforcement of password requirements, including a 12-character minimum and complexity rules for covered accounts.

These documented enterprise password controls support the Password Policy requirement for accounts governed by the inherited services. The separate nonbadged contractor eAuthentication path is addressed under the applicable user-authentication requirements; use of a password on that path does not, by itself, demonstrate a deficient password policy.

The existing SSP/SOP statements and ISD identity-service findings support the documented password-policy implementation. No specific password-policy exception or noncompliant local credential configuration was identified in the reviewed materials.

**Assessment and rationale:** Replace 'will be marked fully implemented' with the completed factual account of the documented enterprise policy. Do not confuse Password Policy with the separate question of MFA enforcement.

---

### 36. PII Storage and Protection

**PDF reference:** Current STARS PDF, page 13; PII encryption descriptions also appear on earlier pages  
**Application team's implementation description:** The text within this row discusses FNS I-GSS password Group Policy requirements rather than describing PII storage safeguards. Other STARS SSP/PIA passages identify sensitive information and application-level encryption, including SSNs and dates of birth.

**Initial Validation / Action Required:** November 6 ISD asked whether all PII is encrypted using USDA/FNA-managed Customer-Managed Keys instead of Microsoft-managed Platform-Managed Keys. The PDF does not show a separate response to that request in this row.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS SSP and Privacy Impact Assessment document the handling and protection of sensitive personal information. Elsewhere in the implementation record, the application team identifies field-level encryption of sensitive data, including Social Security numbers and dates of birth, along with application access restrictions.

The implementation text entered for PII Storage and Protection primarily describes enterprise password Group Policy and does not independently substantiate the requested encryption-key ownership for all PII storage. ISD's November 6 request for confirmation of USDA/FNA-managed Customer-Managed Keys is not answered within the provided row.

The existing material supports implemented PII safeguards, while the specific use and scope of Customer-Managed Keys are not demonstrated by this annual response. Lack of CMK confirmation is an evidence limitation and does not, by itself, establish that PII encryption is absent.

**Assessment and rationale:** Use the actual PII encryption and access documentation for this control, not the misaligned password-policy text. Do not infer the presence or absence of CMKs from Microsoft-managed AVS encryption; document only the supported key-ownership conclusion.

---

### 37. Federated Identity (if applicable)

**PDF reference:** Current STARS PDF, page 13  
**Application team's implementation description:** The SSP identifies external or non-organizational users and describes ICAM Shared Services for external identity. It also identifies some IA-5(9)/IA-8(5) implementation statements as Not Applicable. The source discussion says the STARS Access Control SOP does not specifically demonstrate that federated identity is leveraged for STARS 2.0.

**Initial Validation / Action Required:** November 6 ISD proposed Fully Implemented based on STARS use of OCIO ICAM/eAuthentication, without a distinct documented federation-specific application response.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS SSP describes external and non-organizational user populations and identifies ICAM Shared Services as the enterprise mechanism supporting applicable external identity and authentication functions. ISD's November 6 validation also records STARS use of OCIO ICAM/eAuthentication.

The underlying implementation narrative states that certain federation-related controls were designated Not Applicable and notes that the STARS Access Control SOP does not separately describe a federated identity arrangement for STARS 2.0. Therefore, the record documents shared enterprise identity services but does not independently establish a specific federated trust or relying-party configuration for every external STARS access path.

No evidence of an unauthorized external identity provider or failed federation implementation was identified in the reviewed materials. The use of ICAM/eAuthentication supports the enterprise identity capability, but should not be treated as stand-alone proof that every federation-specific requirement was implemented.

**Assessment and rationale:** This row has an internal applicability conflict. Preserve both the inherited ICAM description and the original Not Applicable analysis rather than automatically treating 'uses ICAM' as proof of a specific federation mechanism.

---

### 38. Device Posture-Based Access

**PDF reference:** Current STARS PDF, page 13  
**Application team's implementation description:** The STARS Access Control SOP describes eAuthentication and Enterprise Active Directory for automated account management and HR-triggered account disablement. It does not itself describe using device compliance or posture signals to grant or block access.

**Initial Validation / Action Required:** November 6 ISD asked the application team whether Device Posture-Based Access is Not Applicable. The November 10 reviewer said this had previously been treated as inherited through eAuthentication and Splunk and suggested checking with UV and Jonathan.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS Access Control SOP documents use of eAuthentication and Enterprise Active Directory for identity and account lifecycle management, including automated account disablement following personnel termination.

The November 10 ISD reviewer identified Device Posture-Based Access as a previously inherited enterprise capability involving eAuthentication and Splunk. The reviewed implementation narrative, however, addresses account management rather than an explicit device-compliance access decision. Splunk event visibility alone is not evidence that access is restricted based on device posture.

The supplied record does not demonstrate a specific unauthorized device being granted access or the absence of the inherited enterprise capability. No independent device-posture enforcement failure is established solely from the lack of a separate application-team confirmation.

**Assessment and rationale:** Record the reviewer-identified inheritance while distinguishing HR account deactivation and SIEM monitoring from actual device posture enforcement. Do not call this an independently verified device-risk gate or an actual missing control.

---

### 39. Software Asset Inventory Automation and Reconciliation

**PDF reference:** Current STARS PDF, page 13  
**Application team's implementation description:** The submitted implementation text refers mainly to RA-10 Threat Hunting and a USDA common control. The November 6 ISD validation notes that Tanium can detect software on STARS servers and that application assets are managed by the infrastructure team under AVS.

**Initial Validation / Action Required:** The November 6 ISD note proposed Fully Implemented based on Tanium software discovery and infrastructure asset ownership. No distinct unanswered application-team request is shown for this item.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The November 6 ISD validation identifies Tanium as the enterprise tooling used to discover software installed on STARS servers. It also records that STARS assets within FNA AVS are managed by the infrastructure team.

These statements support implemented enterprise software asset discovery and centralized infrastructure ownership. The application-team implementation paragraph instead discusses RA-10 Threat Hunting and is not itself direct evidence of software inventory reconciliation.

Tanium's documented discovery capability supports this inventory control. The reviewed materials do not include a full reconciliation report matching every installed software package to an approved baseline, but they also do not identify any specific untracked or unauthorized software asset.

**Assessment and rationale:** Use the ISD Tanium/AVS inventory findings rather than the copied threat-hunting paragraph. Avoid saying a complete reconciliation was independently tested when only the tool capability and management owner are documented.

---

### 40. Threat Hunting

**PDF reference:** Current STARS PDF, page 13  
**Application team's implementation description:** The SSP describes USDA-level threat hunting and the Cyber Incident Response and Recovery Branch with the Threat Hunting and Intelligence Branch as a common security capability. The implementation review notes uncertainty about direct STARS threat-hunting scope. ISD's November 6 note says STARS is onboarded to Splunk and repeats the 2025 Auditable Events Form request.

**Initial Validation / Action Required:** November 6 ISD requested application-team review of the 2025 Auditable Events Form. The November 10 reviewer directed ISD not to duplicate the form-only issue across Threat Hunting, SIEM and logging unless an independent missing implementation is established.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS SSP identifies USDA enterprise threat-hunting functions through the applicable agency-level cyber incident response and threat intelligence capabilities. ISD's November 6 review also documents STARS onboarding to FNA Splunk for security event collection and analysis.

These sources support the availability of inherited enterprise threat-hunting and monitoring capabilities for the STARS environment. Splunk onboarding alone does not establish that every STARS event source is incorporated into a completed hunt or that a particular hunting analytic has been executed against STARS data.

The application team's review of the 2025 Auditable Events Form is tracked once under control #3. The supplied annual materials do not identify a discrete STARS threat-hunting control failure, so the same unanswered form-review request is not repeated as an additional Threat Hunting implementation gap.

**Assessment and rationale:** Cite enterprise hunting inheritance and existing Splunk integration, not an unverified STARS-specific hunt. Cross-reference Auditable Events once and do not downgrade solely for the paperwork request.

---

### 41. SDLC Security Capabilities

**PDF reference:** Current STARS PDF, page 13  
**Application team's implementation description:** The application team states that STARS uses DAST (Invicti), SonarQube, and Tenable to identify vulnerabilities throughout the application lifecycle. SonarQube runs daily; Tenable scans several times weekly in Integration and UAT and weekly in Production; Invicti scans UAT monthly.

**Initial Validation / Action Required:** The November 6 ISD note proposed Fully Implemented because STARS is onboarded to applicable ISD security tools. No additional Action Required question is shown in this row.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS application team documented security testing throughout the software development lifecycle using SonarQube, Invicti, and Tenable. The submitted implementation states that SonarQube performs daily code analysis, Tenable scans the Integration and UAT environments multiple times per week and Production weekly, and Invicti scans the UAT web application environment monthly.

These documented testing activities support implementation of software development lifecycle security capabilities. SonarQube provides static application security testing (SAST), Invicti provides dynamic application security testing (DAST), and Tenable is used for vulnerability scanning; Tenable should not be described as a SAST tool solely from the original implementation wording.

The November 6 ISD validation records onboarding to the applicable enterprise security tools. The reviewed annual evidence supports the described scanning practices without independently establishing that every scan is enforced as an automated CI/CD release gate. No specific absent SDLC security-testing capability was demonstrated in the submitted record.

**Assessment and rationale:** Replace the future-tense Fully Implemented statement with the specific tool roles and scanning cadences. Supported security testing does not need a new generic application-team question; do not invent an automated blocking pipeline.

---

### 42. Vulnerability Management

**PDF reference:** Current STARS PDF, page 13  
**Application team's implementation description:** The application team says it reviews scan outputs daily, handles application-specific issues, collaborates with ICB/ISD on platform remediation, reports vulnerabilities to the STARS COR and business leadership weekly, and participates in biweekly vulnerability-management working group meetings. November 6 scan data lists 1,191 Nessus findings, three Invicti UAT scans with zero findings, and SonarQube reporting seven vulnerabilities and 871 Security Hotspots.

**Initial Validation / Action Required:** The November 6 ISD note states this item tracks vulnerabilities, security hotspots and weaknesses detected by enterprise tools. There is no separate application-team Action Required question in this row.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS documents an established vulnerability-management process involving daily review of security scan results, application-team remediation, coordination with ICB and ISD on platform-related findings, weekly reporting to the STARS COR and business leadership, and participation in biweekly vulnerability-management meetings.

The November 6, 2026 Nessus results identify 1,191 findings: 283 Critical, 717 High, 181 Medium, and 10 Low. The same annual review documents Invicti UAT scans for STARS ORA-UAT on November 1, STARS-UAT on October 29, and STARS OSAWEB-UAT on October 22, each reporting zero vulnerabilities at the time of the scan. SonarQube reported seven vulnerabilities and 871 Security Hotspots on November 6.

The documented scan execution, review, reporting, and remediation coordination support an operational vulnerability-management program. Security Hotspots require review and are not automatically confirmed vulnerabilities. The reported Nessus totals do not, without remediation aging and exception records, establish that all findings remain unremediated or are overdue. The provided annual materials do not identify a specific confirmed violation of the applicable remediation timeline.

**Assessment and rationale:** Credit the daily-review and weekly-reporting process and record the exact November 6 counts. Do not call 1,191 findings overdue, equate hotspots with verified vulnerabilities, or treat the presence of findings as proof that the vulnerability-management process is absent.

---

### 43. Attribute Visibility/Analytics

**PDF reference:** Current STARS PDF, page 14  
**Application team's implementation description:** No separate application-team implementation narrative for attribute-based analytics is shown in this row. The November 6 ISD note records STARS onboarding to FNA Splunk and asserts that Splunk receives the logs. Elsewhere the current checklist identifies some locally retained Apache and database events.

**Initial Validation / Action Required:** November 6 ISD requests that the application team review the STARS Auditable Events Form completed in 2025 and report updates. The reviewer instructed that this form-only issue be tracked once under Auditable Events.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD's November 6 annual review documents STARS onboarding to FNA Splunk for security event collection and monitoring. This establishes an enterprise security visibility capability for the documented STARS log sources.

The application record does not separately describe a particular automated attribute-correlation or behavior-analytics mechanism under this control. The broader Audit and Accountability SOP also identifies certain events retained locally, so the phrase that Splunk receives all STARS logs is not independently supported by the provided evidence.

The application team's review of the 2025 Auditable Events Form is accounted for once under control #3. That outstanding form review is not repeated as a separate Attribute Visibility/Analytics implementation gap. The reviewed evidence does not establish a specific failed analytics rule or missing required attribute source.

**Assessment and rationale:** Replace 'all the logs' with a bounded Splunk visibility statement and cross-reference control #3 once. Do not infer an advanced attribute-analytics implementation from Splunk onboarding alone, but do not label one absent without a specific required capability and evidence.

---

### 44. Identity Risk Profile

**PDF reference:** Current STARS PDF, pages 13–14  
**Application team's implementation description:** The STARS Access Control SOP describes IAL2/AAL2 assurance expectations and user categories, including PIV-capable employees/badged contractors and nonbadged contractor investigators using eAuthentication usernames and passwords without USDA PIV cards. The November 6 ISD note cites OCIO ICAM/eAuthentication.

**Initial Validation / Action Required:** The November 6 ISD note proposes Fully Implemented based on OCIO ICAM/eAuthentication. No separate application-team Action Required request for this control is shown.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The STARS Access Control SOP documents identity assurance and authentication requirements, including IAL2/AAL2 for the applicable user categories. The source distinguishes USDA employees and badged contractors who can use PIV authentication from nonbadged contractor investigators who use eAuthentication credentials without USDA PIV cards.

ISD's November 6 annual validation identifies OCIO ICAM/eAuthentication as the inherited enterprise identity service for STARS. These records support the documented identity-assurance mechanisms and show that authentication requirements are addressed through enterprise identity services.

The submitted evidence does not independently describe a STARS-specific automated identity-risk scoring capability, and identity-assurance levels alone should not be represented as proof of continuous or automated identity-risk profiling. No separately verified failure of an applicable OCIO identity-risk requirement was identified in the reviewed materials.

**Assessment and rationale:** Retain the supported ICAM/eAuth and assurance-level evidence; do not conflate IAL2/AAL2 or PIV with dynamic identity risk scoring. The nonbadged investigator path is documented and should not be silently described as PIV-based.

---

### 45. Automated Access Revocation

**PDF reference:** Current STARS PDF, page 14; related account lifecycle evidence on page 13  
**Application team's implementation description:** The November 6 ISD note says the item will be marked Fully Implemented because STARS uses OCIO ICAM/eAuthentication. The STARS Access Control SOP elsewhere documents Enterprise Active Directory and HR-integrated account deactivation after a personnel termination.

**Initial Validation / Action Required:** The November 6 ISD note proposes Fully Implemented through inherited ICAM/eAuthentication services. No distinct additional application-team Action Required is shown in this row.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** STARS relies on OCIO ICAM/eAuthentication and Enterprise Active Directory for applicable enterprise identity and account-management functions. The STARS Access Control SOP describes an HR-integrated account lifecycle process under which applicable Enterprise Active Directory accounts are automatically disabled following a personnel termination action.

This documented workflow provides direct evidence of an automated account-revocation mechanism and supports the control's implementation for accounts governed by the inherited enterprise process. The November 6 ISD assessment also records use of the shared ICAM/eAuthentication services.

The annual review does not independently inventory every STARS application-role, SQL administrative, or local service account revocation path. No specific account known to remain active after an applicable termination was identified in the provided materials.

**Assessment and rationale:** Use the HR-to-Active Directory disablement evidence, not just the name ICAM. Support the inherited automated revocation mechanism without falsely claiming every STARS-local role or SQL account was individually tested.

---

### 46. Database Backup

**PDF reference:** Current STARS PDF, page 14  
**Application team's implementation description:** The application team's row states 'N/A, STARS uses SQL server via AVS.' The November 9 ISD note restates that the application team considered the item Not Applicable because STARS uses SQL Server through Azure VMware Solution.

**Initial Validation / Action Required:** November 9 ISD records the application's Not Applicable explanation. No separate Action Required to provide SQL backup evidence appears in this row.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** The application team designated this item Not Applicable because STARS uses SQL Server hosted on FNA Azure VMware Solution (AVS), rather than an Azure PaaS database service.

For the checklist's PaaS-specific database backup requirement, the stated architecture supports a narrowly scoped Not Applicable determination. This conclusion does not imply that SQL Server databases or their virtual machines are exempt from backup, restore, and continuity controls.

The reviewed row does not independently document SQL Server backup frequency, backup encryption, retention, or restore-test execution. Those requirements remain part of applicable system contingency planning rather than proof that a PaaS database backup service is deployed.

**Assessment and rationale:** Preserve the application's N/A rationale only for the PaaS-specific control. Do not generalize it into 'STARS SQL Server does not need backups' or invent a backup implementation not described in the PDF.

---

### 47. Log Alerts for Policy Changes

**PDF reference:** Current STARS PDF, page 14  
**Application team's implementation description:** The November 6 ISD note says STARS is onboarded to Splunk and states Splunk receives the logs. The row separately repeats the 2025 Auditable Events Form review request; it does not identify a specific policy-change detection rule or verified alert delivery.

**Initial Validation / Action Required:** November 6 ISD requests review of the 2025 Auditable Events Form and confirmation of any changes.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD's annual review records STARS onboarding to FNA Splunk for centralized security monitoring, with documented event collection and audit review processes supporting enterprise alerting operations.

The supplied implementation record does not independently identify a specific detection rule or alert action triggered by STARS security policy changes. The absence of that individual rule description in the annual response is not evidence that no such alert exists in the inherited Splunk or AVS monitoring environment.

The 2025 Auditable Events Form review is documented under control #3 and is not counted again as a separate Log Alerts for Policy Changes deficiency. No specific policy-change alert that was required but demonstrably absent or failing was identified in the reviewed record.

**Assessment and rationale:** Keep the supported Splunk integration and do not assert that a specific policy-change alert was tested. Per the reviewer, do not repeat the same Auditable Events Form gap in this row without an independent technical finding.

---

### 48. Alert Email Address

**PDF reference:** Current STARS PDF, page 14  
**Application team's implementation description:** No application-team implementation description identifying current alert email recipients is shown in this row. The November 9 ISD note instructs the application team to update the description with the application-team POCs who should receive security-issue alerts for STARS.

**Initial Validation / Action Required:** November 9 ISD Action Required: Application Team to update the implementation description with the POCs who should receive STARS security alerts; response requested in Technical Party POC Updates, column K.

#### Exact text for Final Validation Results

**2026-11-19 ISD Final Validation:** ISD requested on November 9, 2026 that the STARS application team identify the current points of contact who should receive notifications for security issues affecting the application.

The supplied annual review PDF does not include a corresponding application-team response or an updated alert-recipient list for this item. Accordingly, the annual-update record does not substantiate the current STARS security-alert distribution contacts.

This is a documented administrative response and evidence limitation. The absence of an updated recipient list in the PDF does not, by itself, demonstrate that Splunk or other security-alert notifications are disabled or failing. The outstanding annual request is recorded without issuing a duplicate general application-team questionnaire.

**Assessment and rationale:** The specific response to the November 9 request is not shown in the PDF. Record that as a final-validation evidence limitation rather than asserting alerts are not sent. Verify the live POC response column before making an unconditional statement that the team never replied.

---

### 49. Diagnostic Logs are not enabled

**PDF reference:** Not separately present in the updated 14-page STARS PDF; historical row from the earlier 50-item reference  
**Application team's implementation description:** The current PDF does not identify a distinct Diagnostic Logs are not enabled item, an application-team implementation description, or a corresponding current ISD validation note. This label appears only in the older checklist reconciliation.

**Initial Validation / Action Required:** No Action Required statement for this historical item can be attributed to the updated PDF.

#### Source reconciliation note, not paste-ready

**Source reconciliation note, not a Final Validation Results entry:** The peer-reviewed 14-page STARS checklist does not separately contain a Diagnostic Logs are not enabled control. No current application-team response or ISD initial-validation result for this heading was supplied.

No final implementation status or technical deficiency is assigned from this PDF. If this control exists in the authoritative current Excel worksheet, use that row's actual wording and scope to determine the correct final-validation entry. The historical title alone does not establish that diagnostic logging is disabled.

**Assessment and rationale:** Do not paste the source-reconciliation note into a nonexistent final-validation cell or invent an App Service control for FNA AVS.

---

### 50. Other

**PDF reference:** Not separately present in the updated 14-page STARS PDF; historical row from the earlier 50-item reference  
**Application team's implementation description:** The current PDF does not separately show an Other item or additional implementation/validation text. This heading appears in the older 50-item reference only.

**Initial Validation / Action Required:** No Action Required statement for this historical item is identifiable in the updated PDF.

#### Source reconciliation note, not paste-ready

**Source reconciliation note, not a Final Validation Results entry:** The peer-reviewed 14-page STARS checklist does not separately identify an Other control or provide an application-team response or current ISD validation for this heading.

No additional technology, exception, or control status is inferred from the absence of this row. If the current editable workbook retains this heading, its actual contents should govern whether a final-validation comment is required.

**Assessment and rationale:** Do not create a fictitious assessment or assert that no other requirements exist just because this historical row was not included in the updated PDF.

---

## Summary for reviewer

| # | Control | Final validation conclusion |
|---|---|---|
| 1 | Complete Inventory | Existing documentation supports the control; updated inventory review not evidenced |
| 2 | Network Architecture | Existing diagrams documented; outdated hosting references |
| 3 | Auditable Events Form | Form exists; specific event limitations and unanswered review documented once |
| 4 | Data Flow Diagrams | Existing SSP evidence supports control |
| 5 | Network Segmentation | Inherited AHS/AVS responsibility; correct historical wording |
| 6 | Use of GFE for Application Development | Requirement not substantiated; no proven policy violation |
| 7 | Change Control Board | Documented approval supports Fully Implemented |
| 8 | Encryption in Transit | TLS 1.2 verified; TLS 1.3 support not established |
| 9 | Encryption at Rest | PII field-level encryption documented; VM-level limitation acknowledged |
| 10 | PKI Management | Encryption documented; CMK ownership not substantiated |
| 11 | VM/Server Hardening | STIG/hardening scans documented; current remediation status not established by the PDF |
| 12 | Cloud Platform Hardening | Inherited AHS/AVS hardening; historical benchmark and direct subscription visibility limitations |
| 13 | Cloud Service Offerings | FNA AVS hosting documented; no evidence of an unapproved additional cloud offering |
| 14 | Firewall/IDS/IPS | Firewall/IDS documented historically; current implementation is an inherited AHS/AVS function |
| 15 | Web Application Firewall | Apache ModSecurity is the identified WAF mechanism; enforcement/route scope not evidenced |
| 16 | Least Privilege for IAM | Role-based view/update/PII restrictions support Fully Implemented |
| 17 | SSO for Cloud Access (P Accounts) | OCIO ICAM/eAuth documented for AVS cloud access; P-account population not independently sampled |
| 18 | Platform Audit Logging | Splunk forwarding documented; AHS owns platform logs; AEF request cross-referenced only |
| 19 | Host Audit Logging | Host/web audit categories documented; some Apache logs retained locally rather than forwarded |
| 20 | Database Audit Logging | INTEG/UAT/Production database logs forwarded; some detailed SQL/Common DB events remain local |
| 21 | Application Audit Logging | Not a separate control in updated PDF; application logging described elsewhere |
| 22 | Endpoint Security/AV | MDE and Tanium documented; full Windows VM sensor coverage not independently reconciled |
| 23 | Storage Security | Native Azure Storage Account applicability differs from general AVS/SQL storage protection |
| 24 | Database Security | SQL access/auditing and security scans documented; current finding remediation not shown |
| 25 | Limiting Public Access | Public OSA/ORA services exist; no specific unauthorized public endpoint established |
| 26 | Web Application Scanning | Invicti UAT scans documented on three dates with zero reported findings |
| 27 | Operating System Vulnerability Scanning | Tenable/Nessus and dated server scans substantiate vulnerability scanning |
| 28 | Container Scanning | Core STARS reports no containers, but OSA/ORA deployment uses containers; scope matters |
| 29 | Cloud Platform Security Scanning | AHS/AVS inherited platform scanning; reported Defender for Cloud not independently verified |
| 30 | Static Application Security Testing | SonarQube scan performed; seven vulnerabilities and 871 hotspots reported |
| 31 | Code Repository | USDA/FNA GitHub confirmed for STARS, OSA and ORA source and database code |
| 32 | Security Information Event Monitoring | FNA Splunk monitoring documented; local-only event categories and AEF issue kept distinct |
| 33 | DevSecOps Tools | Jenkins CI/CD and SonarQube, Invicti, Tenable security tools documented; pipeline gates not independently established |
| 34 | Multi-Factor Authentication | Inherited ICAM/eAuth MFA identified; nonbadged contractor authentication path not fully resolved by source |
| 35 | Password Policy | Enterprise password controls documented; future-tense determination corrected |
| 36 | PII Storage and Protection | PII encryption/access safeguards documented; CMK ownership not established |
| 37 | Federated Identity (if applicable) | Enterprise ICAM identity capability documented; federation-specific applicability unclear |
| 38 | Device Posture-Based Access | Reviewer-identified inherited device-posture capability; access enforcement not evidenced in SOP |
| 39 | Software Asset Inventory Automation and Reconciliation | Tanium software discovery and FNA AVS asset ownership support inventory function |
| 40 | Threat Hunting | Enterprise threat-hunting and Splunk documented; AEF request cross-referenced only |
| 41 | SDLC Security Capabilities | Daily SonarQube, regular Tenable and monthly UAT Invicti support SDLC security testing |
| 42 | Vulnerability Management | Vulnerability-management workflow documented; 1,191 Nessus findings, seven SonarQube vulnerabilities and 871 hotspots require distinct interpretation |
| 43 | Attribute Visibility/Analytics | Splunk visibility documented; no separate advanced attribute analytics or missing rule established |
| 44 | Identity Risk Profile | IAL2/AAL2 and inherited ICAM identity controls documented; automated identity-risk scoring not independently shown |
| 45 | Automated Access Revocation | HR-integrated EAD disablement documents automated revocation for applicable enterprise accounts |
| 46 | Database Backup | PaaS-specific Database Backup N/A for SQL Server on AVS; ordinary SQL backup obligations remain |
| 47 | Log Alerts for Policy Changes | Splunk monitoring documented; specific policy-change alert rule not independently shown; AEF cross-reference once |
| 48 | Alert Email Address | November 9 alert-recipient update request not answered within supplied PDF; no proven notification outage |
| 49 | Diagnostic Logs are not enabled | Historical heading not present in updated PDF; no invented final validation |
| 50 | Other | Historical heading not present in updated PDF; no invented final validation |

## Rules to apply before pasting into the final worksheet

- **Use the Final Validation Results column**, not Initial Validation, for these statements.
- Keep the original application-team text and ISD question for traceability unless separately authorized to edit them.
- Record a specific **"No additional application-team response was provided"** only after checking the applicable current POC response cell. The scanned PDF alone does not establish each item's complete response history.
- A missing response is distinct from a technical implementation gap. Do not automatically lower a Fully Implemented status on that basis alone.
- Retain current FNA AVS hosting terminology; do not rewrite historical SSP references as if the past DISC environment never existed.
- Track the **2025 Auditable Events Form review once under control #3**, with cross-references elsewhere rather than repeating the same paperwork issue as multiple findings.
- The TLS statement for control #8 records **confirmed TLS 1.2 use**, not a finding that TLS 1.3 is disabled; these are not equivalent.
- Where a final validation asserts approval or verified scope beyond the provided record, the ISD reviewer should check the underlying authorized evidence before sign-off.

## Reference material

- [NIST SP 800-52 Rev. 2](https://csrc.nist.gov/pubs/sp/800/52/r2/final)
- [Microsoft Azure VMware Solution storage architecture](https://learn.microsoft.com/en-us/azure/azure-vmware/architecture-storage)
- [Earlier STARS checklist handoff and evidence review](https://github.com/Nathan-Luevano/test_scripts/blob/main/stars_updated_pdf_final_validation_handoff_2026-11-19.md)
