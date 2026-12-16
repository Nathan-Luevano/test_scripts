# Server Decommissioning SIA | Copy-and-paste template

Generic reusable template. Populate case-specific evidence only in an authorized work environment. This file intentionally contains no customer-specific system identifiers, scan results, correspondence, waiver identifiers, or infrastructure details.

## CR Information

| Field | Details |
|---|---|
| Proposed Change Summary | Non-Production Server Decommissioning |
| Change Type | Decommissioning |
| Request Date | [Date] |
| Planned Deployment Date | [Date] |
| System Categorization | [Verified value] |
| HVA | [Verified value] |
| ISD POC | [Name] |
| ATO Boundary | [Verified value] |
| ATO Expiration | [Verified date] |

## Description of Proposed Changes

Decommission an unused non-production server. Document verified hostname, environment, operating system, resource group, network/subnet, and the approved or submitted decommissioning checklist in the authorized case record.

## ISD Recommendation

Conditionally Approve, subject to reviewer concurrence and applicable policy.

## ISD Analysis

ISD has identified positive security impacts from this server decommissioning change request. Decommissioning an unused server reduces the attack surface. Document outstanding findings and scanning limitations where applicable.

## ISD Security Observations

- **Change Scope:**
  - Identify the retiring server and its function, and document the owner's confirmation of dependencies and continued operational need.
  - Reference the corrected, change-specific decommissioning checklist.
- **Server Decommissioning:**
  - Identify the responsible team and planned disposition.
  - Validate applicable records retention, data and dedicated resource disposition, and inventory updates. Do not claim completion before evidence is available.

## Security Tool Vulnerability Summaries

- **Tenable Nessus:** Record scan date, findings and asset coverage. Zero returned findings do not establish remediation if coverage is uncertain.
- **Invicti:** Distinguish zero findings from no applicable scan or unavailable coverage.
- **SonarQube:** Distinguish zero findings from no applicable scan or unavailable coverage.
- **Microsoft Defender for Cloud:** Group configuration weakness instances by severity. Under each recommendation, record the owner's response, verified waiver scope and expiration, remediation date or pending status. Keep environment-wide findings distinct from findings attributable to the specific retiring resource.

## Detailed ISD Recommendation with Conditions

ISD recommends conditional approval with the following conditions, as applicable:

- Coordinate with the responsible infrastructure team to complete decommissioning, verify applicable resource and data disposition, and notify the inventory POC with the relevant asset identifiers, completion date, ticket number and environment.
- Provide remediation status and planned completion dates for applicable outstanding findings. Complete agreed remediation before go-live where required.
- Verify existing waiver applicability and document non-applicability. For applicable findings that cannot be remediated within required timeframes, follow the authorized waiver process.
- Prioritize overdue vulnerabilities based on risk and severity and comply with current departmental remediation requirements, including any applicable accelerated deadlines.

Retain the current approved template's standard requirements and internal hyperlinks.

## Risk Management Summary

Document owner awareness, scan coverage, outstanding findings, privacy concerns and records management concerns. Qualify uncertain responses.

## Impacted NIST SP 800-53 Controls

- RA-5: Vulnerability Monitoring and Scanning, as applicable.
- CM-8: System Component Inventory, where supported and agreed by the reviewer.

## Internal Reviewer Checklist

- Verify authorization metadata, asset identity, resource group and dependencies.
- Confirm disposition of dedicated resources, records and inventory entries; preserve shared resources.
- Validate actual scan coverage, public exposure and applicable known exploited vulnerability deadlines through authorized sources.
- Confirm waiver scope and expiration against affected resources and recommendation identifiers.
- Distinguish owner-reported status from verified remediation and accepted risk.
- Keep case-specific information in authorized systems only.
