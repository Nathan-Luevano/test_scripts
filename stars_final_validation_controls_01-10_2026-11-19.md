# STARS Security Engineering Checklist: Final Validation, Controls 1-10

**Prepared:** November 19, 2026  
**System:** STARS, currently hosted on FNA Azure VMware Solution (AVS)  
**Scope:** Paste-ready **Final Validation Results** for the first ten controls in checklist order.  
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
