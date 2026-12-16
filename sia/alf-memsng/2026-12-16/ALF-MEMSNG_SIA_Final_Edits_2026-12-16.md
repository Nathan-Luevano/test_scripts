# ALF-MEMSNG | SIA final edits

CR202612081547 | Prepared December 16, 2026 | Proposed informational disposition, pending reviewer concurrence

Working copy for the authorized SIA workspace. Preserve existing agency markings, approved dashboard hyperlinks and standard requirements. Do not treat this as a signed SIA or as verified vulnerability closure.

## CR Information

| Field | Entry |
|---|---|
| Proposed Change Summary | MEMS Testing Server Decommissioning |
| Change Type | IT Infrastructure |
| Request Date | 12/08/2026 |
| Planned Deployment Date (Due Date) | 12/18/2026 |
| Actual Implementation Date | 12/15/2026 (morning, per ALF team) |
| ISD Recommendation | Informational, per leadership direction; confirm template disposition with reviewer |

Retain and verify the system categorization, HVA status, ISD POC, FISMA ATO boundary and ATO expiration date in the current CR. They are not independently established by the current evidence package. Do not use the prior CR's values without validation.

## Description of Proposed Changes

Decommissioning of the MEMS Windows testing server within the ALF environment, including removal of associated storage volumes and unnecessary network configurations.

## ISD Recommendation

Informational (per Tim Smith's 12/11/2026 authorization; confirm how to represent this in the SIA template).

## ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

ISD has identified positive security impacts from this change request associated with the decommissioning of the MEMS Windows testing server and the reduction of potential vulnerability exposure. There are outstanding vulnerabilities identified by the following vulnerability scanning tool(s): Tenable Nessus.

## ISD Security Observations

- **MEMS Windows Testing Server Decommissioning:**
  - On 12/11/2026, Tim Smith authorized the decommissioning of the MEMS Windows testing server and indicated that CCB could review the change request as Informational.
  - The ALF team confirmed that the server was decommissioned on 12/15/2026 and that associated storage volumes and unnecessary network configurations were removed.
  - The System Decommissioning Checklist was provided for ISD review.
- **NemesIIS Vulnerability:**
  - [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) is a Critical severity remote code execution vulnerability affecting applicable Microsoft IIS and ASP.NET configurations.
  - This vulnerability is identified as a [CISA Known Exploited Vulnerability (KEV)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), with a remediation deadline of 12/12/2026. The KEV entry also calls for forensic triage.
  - Authorization to proceed with the server decommissioning was provided as part of the correspondence regarding this vulnerability.

## Security Tool Vulnerability Summaries

### Tenable Nessus Vulnerability Summary

The Tenable Nessus tool, used for infrastructure and network vulnerability scanning, identified 91 vulnerabilities (18 Critical, 45 High, 25 Medium, and 3 Low) within ALF assets (scan results from 12/14/2026 02:56:57 AM ET). For detailed information on Nessus vulnerabilities, please see the Nessus Vulnerability Instance Dashboard (retain existing hyperlink).

**Note:** On 12/15/2026, the ALF team stated that the outstanding SQL Server and OpenSSL vulnerabilities were scheduled for remediation during the normal maintenance windows on 12/15/2026 and 12/17/2026. Remediation remains subject to validation through subsequent scan results.

**ALF-Platform: Scan results from 12/14/2026 02:56:57 AM ET**

**Outside Permitted Remediation Timeframes: 5 vulnerabilities (per supplied report; validate against current policy)**

- Responsibility of Application Team: 1 vulnerability (source report classification; validate owner).
  - 1 Critical Severity Vulnerability:
    - Security Updates for Microsoft SQL Server (November 2026): 1 instance present since 11/18/2026.
    - Note: The ALF team stated that remediation is scheduled during the 12/15/2026 and 12/17/2026 maintenance windows. Closure is pending validation.
- Responsibility of Platform Owner: 4 vulnerabilities.
  - 4 High Severity Vulnerabilities:
    - OpenSSL 3.5.0 to versions prior to 3.5.10 Multiple Vulnerabilities: 4 instances present since 11/13/2026.
    - Note: The ALF team stated that remediation is scheduled during the 12/15/2026 and 12/17/2026 maintenance windows. The response did not explicitly confirm whether these findings remain contingent on Tanium-provided updates.

**Within Permitted Remediation Timeframes: 86 vulnerabilities (per supplied report)**

- Responsibility of Application Team: 81 vulnerabilities (17 Critical, 36 High, 25 Medium, 3 Low).
- Responsibility of Platform Owner: 5 High vulnerabilities.

Retain the complete original itemized findings from ALF-MEMSNG SIA.pdf, pages 5-6, including the five additional within-timeframe OpenSSL findings. Do not remove, reclassify or assign ownership based on the email alone. Refresh findings and validate applicable deadlines before submission. If both notes are used under individual findings, omit the duplicate top-level maintenance note, or use the top-level note only for concision.

### Invicti Vulnerability Summary

The Invicti tool, used for dynamic application security testing (DAST), identified 0 vulnerabilities within ALF websites (as of 12/14/2026). For detailed information on Invicti vulnerabilities, please see the Invicti Vulnerability Instance Dashboard (retain existing hyperlink).

### SonarQube Vulnerability Summary

The SonarQube tool, used for static application security testing (SAST), is not currently scanning any ALF codebases (as of 12/14/2026). For detailed information on vulnerabilities, please visit the SonarQube Dashboard (retain existing hyperlink).

No application code changes are identified in this infrastructure decommissioning CR. Do not interpret the absence of SAST results as zero vulnerabilities. These tool summaries describe ALF scope, not all MEMS NextGen application assets.

## Detailed ISD Recommendation

ISD recommends that this change request be reviewed as Informational, in accordance with the authorization provided on 12/11/2026.

Ensure the completed System Decommissioning Checklist is appended to the change request and applicable system component inventories are updated.

Outstanding vulnerabilities associated with operational assets must continue to be tracked and remediated in accordance with applicable USDA departmental and federal vulnerability remediation requirements.

Do not impose retrospective deployment approval conditions. These are follow-up actions; any formal disposition must be confirmed with the reviewer. Retain the current approved standard USDA/FNA requirements block without copying outdated leadership names or superseded timeframes from the reference SIA.

## Risk Management Summary

| Question | Proposed response |
|---|---|
| Is the technical lead/project lead aware of potential security-related issues/challenges? | Yes |
| Have components and/or software been scanned for vulnerabilities/baseline compliance? | Yes |
| Are there any known vulnerabilities based on the information provided in the change request? | Yes (ALF-level findings; target exposure not independently established) |
| Were any privacy/PII concerns identified based on the information provided in the change request? | No identified concerns, subject to records/incident retention verification |
| Were any record management concerns identified based on the information provided in the change request? | No identified concerns, subject to review of the checklist's N/A entries and preservation requirements |

## Impacted NIST SP 800-53 Controls

| Control | Description | Status |
|---|---|---|
| [CM-8](https://csf.tools/reference/nist-sp-800-53/r5/cm/cm-8/) | System Component Inventory | Notify applicable inventory POCs and verify inventories are updated following decommissioning. |
| [RA-5](https://csf.tools/reference/nist-sp-800-53/r5/ra/ra-5/) | Vulnerability Monitoring and Scanning | Validate remediation or asset retirement and address outstanding findings within applicable remediation timeframes. |

## Internal verification only (not SIA text)

- Verify the populated checklist (current evidence package, pages 1-4) is appended to the CR, is dated and identifies the component. The supplied copy contains generic header/footer placeholders. It marks ISD notification and cloud resource removal/disablement complete, but records several data disposition and sanitization items N/A. Verify these dispositions and any retention or incident preservation requirements with the responsible owners; do not treat N/A as evidence of sanitization.
- Confirm with Mike whether informational review requires a formal SIA. Do not assume Tim's authorization was a blanket exception to vulnerability deadlines or forensic requirements.
- Coordinate with UV/CPOC to confirm exact mitigation/stop time, exposure, applicable KEV deadline, forensic triage status and evidence retention. The reported final decommission date is after the KEV deadline; the earlier stopped status may be relevant but its timing and effectiveness are not established. Do not assume compromise or clearance.
- Check latest Nessus and Wiz records, as applicable, after maintenance. Verify which findings map to the retired component and which remain on operational assets. If any mandatory remediation is overdue, coordinate escalation in accordance with current departmental guidance. Do not use the old generic 14/30-day schedule without verifying the current applicable rules.
- Check the OpenSSL plugin evidence and approved vendor advisories for Tanium ownership; the maintenance response does not establish Tanium dependency. Verify remaining SQL and OpenSSL remediation following 12/17; no need to request the same dates again.
- Retain correspondence and supporting checklist in the approved CR workspace. No new code review condition is proposed.

## Optional reply to ALF

Hi Joyce,

Thank you for the confirmation and updates!

Best,
Nathan

## Public references

- Microsoft advisory: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748
- CISA KEV catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Tenable research (KEV deadline and triage): https://www.tenable.com/blog/cve-2026-142748-nemesiis-faq-remote-code-execution-in-microsoft-iis-asp-net-framework
- CISA BOD 26-04 announcement: https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a
- NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

Internal source basis: supplied current evidence PDF (checklist, scan summaries), prior ALF SIA (format/control reference only), CR screenshot, leadership authorization dated 12/11/2026, and ALF correspondence dated 12/15/2026. No live agency records were independently accessed.
