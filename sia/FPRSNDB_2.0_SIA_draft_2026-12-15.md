# FPRSNDB 2.0 | SIA working draft

CR202612092028 | Review date: 12/15/2026

For use in approved internal storage. Draft recommendation pending final asset-scope and disposition validation. Bracketed items require verification; do not treat them as final statements.

## CR Information

| Field | Details |
|---|---|
| Proposed Change Summary | Server Decommissioning |
| Change Type | IT Infrastructure |
| Application | FPRSNDB 2.0 (FPRSNDB Modernization) |
| Request Date | Verify against authoritative CR record |
| Planned Deployment Date (Due Date) | 12/18/2026 (per supplied Planner screenshot) |
| Current System Categorization Level | Verify |
| High Value Asset (HVA) | Verify |
| ISD POC | Nathan Luevano |
| FISMA ATO Boundary | Verify |
| ATO Expiration Date | Verify |

## Description of Proposed Changes

This change request includes the decommissioning of two Windows Server 2016 servers previously utilized during the prototyping phase of FPRSNDB 2.0. The application team confirmed that the servers are no longer required and that the FPRSNDB 2.0 codebase will not be impacted.

## ISD Recommendation

Approve, pending internal verification of asset-scoped security findings and applicable decommissioning requirements. If the disposition requirements remain unresolved, select Conditionally Approve and use the condition below. Escalate any applicable overdue KEVs per governing guidance.

## ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

ISD has identified positive security impacts from this change request through the decommissioning of unused Windows Server 2016 infrastructure, reducing the overall attack surface. No adverse security impacts have been identified based on the information provided.

[Use the second sentence only after the remaining internal scope and disposition checks are completed. Add an applicable outstanding findings sentence if verified.]

## ISD Security Observations

- **Server Decommissioning:**
  - The application team confirmed that both servers were used during the prototyping phase of FPRSNDB 2.0 and are no longer required.
  - The application team confirmed that the FPRSNDB 2.0 codebase will not be impacted by this change.
  - [Windows Server 2016](https://learn.microsoft.com/lifecycle/products/windows-server-2016) reaches the end of extended support on January 12, 2027 (Microsoft lifecycle date). Decommissioning the unused servers prior to end of support reduces the overall attack surface.
- **System Decommissioning Checklist:**
  - The application team provided a System Decommissioning Checklist for the two servers. Applicable resource disposition and inventory updates should be verified following decommissioning.

## Security Tool Vulnerability Summaries

### Tenable Nessus Vulnerability Summary

[Insert verified results for the two servers and scan date. If no matching scan results can be verified, document the coverage gap rather than stating zero vulnerabilities.]

### Invicti Vulnerability Summary

[Confirm whether a relevant web target exists. If none, document why DAST is not applicable to the component retirement. Otherwise insert verified results and scan date.]

### SonarQube Vulnerability Summary

The application team confirmed that the identified SonarQube findings are associated with the legacy FPRS/NDB application and not FPRSNDB 2.0, which is a separate modernization effort. Therefore, these findings are not being attributed to this change request and should continue to be tracked separately.

[Do not state zero modernization findings without a matching scan. Previously reviewed legacy findings are not resolved by this CR.]

### Microsoft Defender for Cloud / Wiz

[Insert verified asset-scoped results if available and applicable. Do not reuse results from the separate Azure DevOps CR. Check applicable KEV exposure and coordinate with the vulnerability management team as appropriate.]

## Detailed ISD Recommendation

ISD recommends approval.

[Use only if final validation supports approval. Otherwise: ISD recommends conditional approval with the following condition: The application team must coordinate with CEC to complete applicable data and resource disposition requirements and notify ISD upon completion of decommissioning to ensure applicable inventories and security tools are updated.]

Retain the standing USDA and FNA requirements from the approved SIA template unchanged.

## Risk Management Summary

| Question | Response |
|---|---|
| Is the technical lead/project lead aware of potential security-related issues/challenges? | Yes, correspondence received |
| Have components and/or software been scanned for vulnerabilities/baseline compliance? | Verify asset-scoped scan coverage |
| Are there any known vulnerabilities based on the information provided in the change request? | Verify applicable findings; exclude unrelated legacy findings |
| Were any privacy/PII concerns identified based on the information provided in the change request? | None identified in supplied change description; verify data disposition |
| Were any record management concerns identified based on the information provided in the change request? | Verify retention applicability before marking No |

## Impacted NIST SP 800-53 Controls

| Control | Description | Status |
|---|---|---|
| CM-8 | System Component Inventory | Update applicable system inventories following decommissioning. |
| MP-6 | Media Sanitization | Verify applicable media sanitization and data disposition requirements. |
| RA-5 | Vulnerability Monitoring and Scanning | Include if asset-scoped findings or coverage gaps require tracking. |

## Internal reviewer notes (do not paste into final SIA)

- 12/14/2026: application team provided checklist and confirmed prototyping use, no longer required, no codebase impact and legacy SonarQube scope.
- 12/15/2026: Cliferd confirmed FPRSNDB 2.0 or FPRSNDB Modernization. Request correction of CCB title through normal process if necessary.
- Checklist Section 7 lists resource disposition/sanitization as N/A because the servers were prototyping servers. Confirm CEC process covers applicable disks and data, and determine whether any retention obligations exist. N/A is not evidence that removal or sanitization already occurred.
- Confirm both server records, current scan coverage, applicable findings and any overdue KEVs; do not infer public exposure from an address alone.
- No CVE is directly established by the change description or the Windows support date. Do not insert generic Windows CVEs without evidence of applicability.
- Do not claim decommissioning is complete; the supplied checklist describes planned actions.

## Public references

- [Windows Server 2016 lifecycle](https://learn.microsoft.com/lifecycle/products/windows-server-2016)
- [Azure VM and attached resource deletion](https://learn.microsoft.com/en-us/azure/virtual-machines/delete)
- [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final)
- [CISA KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
