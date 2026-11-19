# STARS Security Engineering Checklist: Final Validation, Controls 1-20

**Prepared:** November 19, 2026  
**System:** STARS, currently hosted on FNA Azure VMware Solution (AVS)  
**Scope:** Paste-ready **Final Validation Results** for the first twenty controls in checklist order.  
**Basis:** The updated peer-reviewed 14-page STARS checklist and the November 10 reviewer feedback, together with the user's confirmation that **STARS TLS 1.2 was verified**.  
**Review status:** Draft wording for ISD reviewer approval; no claim of access to live Azure, AVS, ICAM, Splunk, Tenable, or application-team response systems.

> **Important:** The source PDF contains application-team implementation descriptions and ISD's original annual Action Required questions. An unanswered follow-up is an evidence/process fact, **not automatically proof of a missing security control**. The final-validation wording below is based on the existing record and should not be represented as independently verified beyond the evidence identified. Where a no-response statement is needed, verify the applicable Technical Party POC Updates cell.

## Control-by-control final validation text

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
