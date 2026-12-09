# PSTTT SIA | Public research and drafting reference

Review date: 2026-12-09. This is a public-source analyst reference, not a completed agency assessment. Use the approved internal environment to populate release details, scan inventories, communications, authorization metadata and dispositions. No internal evidence is reproduced here.

## SIA section checklist

| Section | Drafting guidance |
|---|---|
| CR Information | Short proposed change summary, change type, request and deployment dates, categorization, HVA, ISD POC, authorization boundary and current ATO expiration. Verify rather than reuse historical metadata. |
| Description of Proposed Changes | Use signed release notes and approved scope; identify deployment environment, dependency and rollback/validation requirements. |
| ISD Recommendation | Approve, Conditionally Approve or Defer based on applicable requirements and reviewer concurrence. |
| ISD Analysis | Use the established wording: ISD has identified positive security impacts / has not identified adverse security impacts / has identified security impacts from this change request. Identify scanning tools with verified outstanding findings. |
| ISD Security Observations | Describe security-relevant changes, evidence, validation and residual risk. For actual software upgrades, verify old and target version, release and support lifecycle dates, CVEs, fixed version and newer supported patches. Do not assume an upgrade exists. |
| Nessus Summary | Scan date, severity totals, remediation status, responsible party, severity and finding. Distinguish reported progress from verified closure. |
| Invicti Summary | Current DAST scan, scoped targets, severity and disposition. |
| SonarQube Summary | Current SAST repository/branch, vulnerability and hotspot counts; review hotspots separately. |
| Wiz / Defender | Review independently where applicable. Never infer zero findings from missing evidence. |
| Detailed ISD Recommendation | Concise actionable conditions, responsible owner, applicable dates and verification evidence. |
| Separate requirements | Preserve the approved template and current leadership notification list. |
| Risk Management Summary | Lead awareness, scan coverage, known vulnerabilities, privacy/PII and records management; resolve uncertain answers. |
| Impacted NIST controls | RA-5 for scanning; AC-3 if access enforcement changes; SI-12(2) if minimizing PII in test data applies. Verify baseline and reviewer concurrence. |

## Public vulnerability research (checked December 9, 2026)

These are public advisory examples. Their inclusion does not establish that any system has the vulnerability, uses a given version, or is publicly exposed.

- **Microsoft SQL Server November 2026:** Tenable plugin 380362 references KB5126967 and 19 RCE CVEs: CVE-2026-116930, CVE-2026-116945, CVE-2026-118106, CVE-2026-116931, CVE-2026-116933, CVE-2026-116937, CVE-2026-116938, CVE-2026-116941, CVE-2026-116942, CVE-2026-116946, CVE-2026-116947, CVE-2026-67372, CVE-2026-67374, CVE-2026-67391, CVE-2026-67632, CVE-2026-67637, CVE-2026-67646, CVE-2026-88111 and CVE-2026-94511. The first three involve unauthorized attackers; the others involve authorized attackers. Verify the exact servicing branch and patch with Microsoft. [Tenable](https://www.tenable.com/plugins/nessus/380362), [Microsoft](https://support.microsoft.com/help/5126967).
- **SQL Server Management Studio September 2026:** CVE-2026-65669, elevation of privilege. Distinct from the SQL Server engine. Confirm installed build and use the applicable security update. [Tenable](https://www.tenable.com/plugins/nessus/344797), [MSRC](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-65669).
- **Command Path Injection:** Tenable plugin 345664 checks potentially unsafe PATH configurations; assess writable locations and execution context. No CVE inferred solely from the configuration label. [Tenable](https://www.tenable.com/plugins/nessus/345664).
- **TLS certificate hostname mismatch:** Check intended DNS name, SAN coverage, SNI and certificate bindings. Reissue or reconfigure as appropriate, then retest. No CVE inferred solely from label.
- **Intel BHI:** CVE-2022-0001, speculative-execution information disclosure; confirm CPU, firmware and OS mitigations. An expired waiver is not evidence of current risk acceptance. [Tenable](https://www.tenable.com/plugins/nessus/302873), [Microsoft](https://support.microsoft.com/help/4072698), [Intel](https://www.intel.com/content/www/us/en/developer/articles/technical/software-security-guidance/technical-documentation/branch-history-injection.html).
- **TAN-2026-116:** CVE-2026-108323, client resource-consumption DoS, vendor Medium 6.5. Vendor fixed builds 7.7.3.8351, 7.8.2.1263 and 7.8.4.1394 or later on respective branches. Check actual scanner version thresholds against vendor guidance; no workaround listed. [Tanium](https://advisories.security.cloud.tanium.com/TAN-2026-116/).
- **TAN-2026-086:** CVE-2026-108324, client DoS, vendor Medium 6.5. Fixed 7.8.2.1258 and 7.8.4.1394 or later; no workaround listed. Both Tanium advisories concern the client, not OpenSSL. Coordinate approved package releases with endpoint owner. [Tanium](https://security.tanium.com/TAN-2026-086).
- **TNS-2026-37:** Nessus Agent 11.2.4, released 11/17/2026, fixes bundled libexpat CVE-2026-118370, CVE-2026-113351 and CVE-2026-115506. Upgrade complete vendor-supported package rather than individual embedded libraries. [Tenable plugin](https://www.tenable.com/plugins/nessus/385902), [vendor advisory](https://www.tenable.com/security/TNS-2026-37).
- **VMSA-2026-0009:** VMware Tools CVE-2026-123894, SAML token signature bypass affecting Windows guests with Guest Alias mapping and local privileged process access. Fixed in 12.5.5 (12.4.10 for 32-bit Windows) or 13.1.5.0 and later. Validate guest configuration and supported branch. [Tenable](https://www.tenable.com/plugins/nessus/383422), [Broadcom](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/VMSA-2026-0009--VMware-vCenter--Tools--and-SDDC-Manager-updates-address-multiple-vulnerabilities--CVE-2026-123890--CVE-2026-123891--CVE-2026-123892--CVE-2026-123893--CVE-2026-123894-/39495).

## Risk-based deadlines

BOD 26-04 was announced June 10, 2026. The risk-based framework evaluates public exposure, KEV membership, automatability and technical impact. Outcomes include 3, 14 and 60 calendar days or remediation at system upgrade; some 3-day cases require forensic triage. Validate controlling agency implementation and the start of the remediation clock, any applicable KEV-specific deadline and departmental overlay. Do not infer risk attributes from CVSS alone. The retrieved public KEV catalog was version 2026.12.08; preliminary text searches did not establish matches for the listed CVEs, but a complete machine-readable comparison remains required. No asset-specific clearance is implied.

- [CISA announcement](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a)
- [BOD 26-04](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) (direct page unavailable during review)
- [CISA KEV JSON](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json)
- [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)

## Reviewer checklist

- Verify current ATO and authoritative system metadata.
- Validate access restrictions server-side and verify nonproduction data protection where applicable.
- Review current scanner coverage and findings; reconcile counts and validate exact CVEs and package versions.
- Check relevant vulnerability trackers and coordinate remediation with responsible owners.
- Require specific remediation dates and verify approved exception scope and expiry.
- Retain historical scan-date groupings separately from current deadline classifications.
- Escalate mandatory deadline breaches; do not interpret conditional approval as an extension.
- Use the approved environment for the final assessment and evidence.
