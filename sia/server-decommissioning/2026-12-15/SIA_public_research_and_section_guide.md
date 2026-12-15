# Server decommissioning: SIA copy-ready section guide

Review date: 2026-12-15

This is a reusable, sanitized working reference. Populate the bracketed fields from approved internal evidence. Keep completed internal SIAs, asset identifiers, correspondence and vulnerability exports in approved storage.

## CR information
- Proposed change summary: **Server Decommissioning**
- Change type: IT Infrastructure
- Application, CR number, request/deployment dates, categorization, HVA, ATO boundary and expiration: copy from authoritative records.

## Description of Proposed Changes
This change request includes the decommissioning of unused development servers previously utilized during the prototyping phase of [application]. The servers are no longer required, and the application team has confirmed that the application codebase will not be impacted.

## ISD Recommendation
**Approve**, subject to internal validation before finalization. If applicable disposition requirements remain unresolved, use Conditional Approval with the specific condition below. Escalate applicable overdue KEVs according to the governing policy rather than treating this recommendation as a waiver.

## ISD Analysis
ISD has identified positive security impacts from this change request through the decommissioning of unused infrastructure, reducing the overall attack surface. No adverse security impacts have been identified based on the information provided, subject to verification of applicable disposition requirements and security findings.

## ISD Security Observations
- **Server Decommissioning**
  - The application team confirmed that the servers were used during prototyping and are no longer required.
  - The application team confirmed that the modernization codebase will not be impacted.
  - Decommissioning unused infrastructure reduces the overall attack surface.
- **Operating System Lifecycle**
  - [Windows Server 2016](https://learn.microsoft.com/lifecycle/products/windows-server-2016) reaches the end of extended support on January 12, 2027 (Microsoft lifecycle date).
- **System Decommissioning Checklist**
  - The application team provided a System Decommissioning Checklist. Applicable resource disposition and inventory updates should be verified following decommissioning.
  - Verify whether data retention and media disposition obligations are applicable; test or prototype status alone does not establish that they are inapplicable.

## Security Tool Vulnerability Summaries
- Tenable Nessus: enter asset-scoped results and scan date from the approved dashboard. If no matching data is available, state that coverage/results could not be verified, not zero findings.
- Invicti: enter applicable target results; if no relevant target exists, document the scope rationale.
- SonarQube: distinguish the modernization codebase from a separate legacy project. Existing legacy findings remain subject to independent tracking and should not be attributed to the modernization decommissioning. Do not assert zero findings without verified scan evidence.
- Microsoft Defender for Cloud / Wiz: verify findings scoped to the actual resources, exposure and applicable KEVs. Do not import findings from an unrelated change.
- No specific CVEs are established by the lifecycle observation itself.

## Detailed ISD Recommendation
ISD recommends approval.

If disposition is not adequately addressed, use conditional approval instead:
- The application team must coordinate with the infrastructure owner to complete applicable data and resource disposition requirements and notify ISD upon completion of decommissioning so system inventories and security tools can be updated.

Retain standing organizational requirements from the approved SIA template.

## Risk Management Summary
- Technical/project lead aware: Yes if documented.
- Components/software scanned: verify actual scope and evidence; do not assume.
- Known vulnerabilities: verify findings applicable to the scoped assets.
- Privacy/PII concerns: no concerns identified in the change description only if supported; confirm disposition and retention applicability.
- Records management concerns: verify whether records exist or require retention before marking No.

## Impacted NIST SP 800-53 controls
| Control | Description | Status |
|---|---|---|
| CM-8 | System Component Inventory | Update inventory following removal. |
| MP-6 | Media Sanitization | Verify applicable disposition and sanitization requirements. |
| RA-5 | Vulnerability Monitoring and Scanning | Include if applicable findings or coverage require tracking. |

## Public references
- [Microsoft Windows Server 2016 lifecycle](https://learn.microsoft.com/lifecycle/products/windows-server-2016)
- [Azure VM and attached resource deletion](https://learn.microsoft.com/en-us/azure/virtual-machines/delete)
- [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [NIST SP 800-88 Rev. 2: Guidelines for Media Sanitization](https://csrc.nist.gov/pubs/sp/800/88/r2/final)
- [CISA Known Exploited Vulnerabilities Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
