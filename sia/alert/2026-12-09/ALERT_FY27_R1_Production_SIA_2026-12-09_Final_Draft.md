# ALERT FY27 Release 1 to Production | Security Impact Analysis

**Final-review draft:** 12/09/2026. For authorized internal review only. Not an approved SIA.

**Submission status:** Pending separate Wiz review, UV/CPOC reconciliation, and confirmation of current departmental remediation requirements. Historical scan results and reported remediation are not represented as independently verified closure.

## CR Information

| CR Information | Details |
|---|---|
| CR number | CR202612031432 (confirmed in application-team correspondence) |
| Proposed Change Summary | ALERT FY27 Release 1 to Production |
| Change Type | Release |
| Request Date | 12/03/2026 (inferred from CR identifier; verify against current CR) |
| Planned Deployment Date (Due Date) | 12/14/2026 (release notes indicate this date; confirm current CR) |
| Current System Categorization Level | Moderate (previous SIA; verify) |
| High Value Asset (HVA) | Yes (previous SIA; verify) |
| ISD POC(s) for this SIA | Nathan Luevano (verify assignment) |
| FISMA ATO Boundary | FNA ALERT (previous SIA; verify) |
| ATO Expiration Date | 06/02/2029 (previous SIA; verify) |

## Description of Proposed Changes

This change request seeks approval to deploy ALERT FY27 Release 1 to the Production environment. The quarterly maintenance release includes new features, functional enhancements, defect corrections, and software upgrades.

- Update applicable ALERT system and documentation references to display SNAP Number and FNA.
- Enable Terminal ID exclusions in store-level reports and automatically apply exclusions to supporting CAD reports and monthly store activity totals. Add Card Acceptor ID information to applicable transaction reports.
- Enhance Case Analysis Document (CAD) and Case Sanction Recommendation (CSR) functionality to support multiple return reasons, with corresponding database and activity report changes.
- Correct return-reason counts, transaction search results, terminal exclusions, flagged transaction totals, and month-end activity reporting.
- Update database views shared with STARS to support CAD/CSR history changes (ALT-4780).
- Replace deprecated SQL Server Native Client 11 (SQLNCLI11) OLE DB connection managers and applicable SQL Server Agent job configurations with the supported Microsoft OLE DB Driver for SQL Server (ALT-4774).
- Upgrade Apache Tomcat 11 and Spring Framework 7.0 (ALT-4784 and ALT-4785).

The complete FY27 Release 1 release notes (version 1.0, dated 12/03/2026) provide the detailed release scope. Production deployment is planned for 12/14/2026, subject to confirmation against the current CR.

## ISD Recommendation

**Conditionally Approve** (proposed, subject to completion of ISD pre-submission verification and reviewer concurrence).

## ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

ISD has identified positive security impacts from the planned software upgrades associated with this ALERT FY27 Release 1 Production change request. There are outstanding vulnerabilities identified by Tenable Nessus. The release is expected to address applicable Apache Tomcat and Spring Framework findings, pending deployment verification and subsequent scanning. Additional security fixes are available for the proposed software versions. As of 12/08/2026, no remaining KEVs were identified in the reviewed ALERT Nessus data, and tracked findings were reported as remediated. Separate Wiz review and reconciliation with UV and CPOC remain pending.

## ISD Security Observations

This change request includes the following software updates:

### Apache Tomcat

- Upgrade to Tomcat 11.0.29, based on the prior UAT confirmation (Production patch version pending verification). Tomcat 10.1.x and 11.0.x remain supported, with no announced EOL date.
- The upgrade addresses applicable vulnerabilities in older releases, including [CVE-2026-101296](https://nvd.nist.gov/vuln/detail/CVE-2026-101296) (authentication bypass) and [CVE-2026-101356](https://nvd.nist.gov/vuln/detail/CVE-2026-101356) (HTTP/2 information disclosure), fixed in 11.0.27, and [CVE-2026-106012](https://nvd.nist.gov/vuln/detail/CVE-2026-106012), [CVE-2026-116830](https://nvd.nist.gov/vuln/detail/CVE-2026-116830), [CVE-2026-118028](https://nvd.nist.gov/vuln/detail/CVE-2026-118028) and [CVE-2026-117517](https://nvd.nist.gov/vuln/detail/CVE-2026-117517), covered by the 11.0.29 advisories.
- [CVE-2026-133325](https://nvd.nist.gov/vuln/detail/CVE-2026-133325) (Critical) affects 11.0.29 when clustering uses TLS 1.3/TLS-PSK. The ALERT team confirmed clustering is disabled. Tomcat 11.0.30, announced 12/08/2026, addresses this vulnerability. ISD recommends evaluating the newer version and verifying remediation of the older Tomcat findings.

### Spring Framework

- Upgrade to Spring Framework 7.0.9. The exact previous version is unconfirmed. Spring 5.3.x and 6.2.x reached OSS EOL in August 2024 and June 2026, respectively; 7.0.x remains supported through July 2027 under the published OSS lifecycle.
- Version 7.0.9 addresses [CVE-2026-47892](https://spring.io/security/cve-2026-47892/) (header predicate bypass), [CVE-2026-47890](https://spring.io/security/cve-2026-47890/) and [CVE-2026-59313](https://spring.io/security/cve-2026-59313/) (SSE stream corruption), [CVE-2026-47888](https://spring.io/security/cve-2026-47888/) (memory leak), [CVE-2026-47885](https://spring.io/security/cve-2026-47885/) (multipart size limit bypass) and [CVE-2026-59314](https://spring.io/security/cve-2026-59314/) (response splitting). The team stated the outstanding Spring findings will be addressed in this release.
- [Version 7.0.11](https://github.com/spring-projects/spring-framework/releases/tag/v7.0.11), released 11/19/2026, addresses 13 CVEs affecting 7.0.9 (1 High, 11 Medium, 1 Low; no Critical), based on vendor severity ratings.
  - High: [CVE-2026-59374](https://spring.io/security/cve-2026-59374/) (indexed data binding restrictions bypass).
  - Medium: [CVE-2026-59389](https://spring.io/security/cve-2026-59389/), [CVE-2026-59390](https://spring.io/security/cve-2026-59390/), [CVE-2026-59391](https://spring.io/security/cve-2026-59391/), [CVE-2026-59392](https://spring.io/security/cve-2026-59392/), [CVE-2026-59393](https://spring.io/security/cve-2026-59393/), [CVE-2026-59394](https://spring.io/security/cve-2026-59394/), [CVE-2026-59398](https://spring.io/security/cve-2026-59398/), [CVE-2026-59418](https://spring.io/security/cve-2026-59418/), [CVE-2026-59419](https://spring.io/security/cve-2026-59419/), [CVE-2026-59430](https://spring.io/security/cve-2026-59430/), [CVE-2026-59431](https://spring.io/security/cve-2026-59431/).
  - Low: [CVE-2026-59429](https://spring.io/security/cve-2026-59429/) (PathPattern DoS).
  - None of these 13 CVEs were listed in the [CISA KEV catalog, version 2026.12.08](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json), checked 12/09/2026. The ALERT team stated a separate patch release is required. ISD recommends assessing applicability and implementing security fixes within applicable remediation timeframes.

### Microsoft OLE DB Driver for SQL Server

- Replace deprecated SQL Server Native Client 11 (SQLNCLI11) with Microsoft OLE DB Driver 19.4.1.0. The exact legacy build is unconfirmed; Native Client has limited component-specific support exceptions. Driver 19 mainstream support ends 01/11/2028.
- Version [19.4.4](https://learn.microsoft.com/en-us/sql/connect/oledb/release-notes-for-oledb-driver-for-sql-server#1944), released 11/30/2026, includes security fixes for parameter handling and processing server responses. Microsoft does not identify specific CVE IDs or severity ratings for these fixes in its release notes, and no matching public CVE advisory was identified in the review on 12/09/2026. No driver-specific Nessus finding is established.
- The team selected 19.4.1.0 when development began and stated that 19.4.4 can be tested and deployed later if required. ISD recommends evaluating the newer version and validating database connectivity, authentication and encryption.

### Application functionality and integration

- Validate reporting accuracy, authorized access and transaction data integrity for Terminal ID exclusions, CAD/CSR changes and shared STARS database views.

## Security Tool Vulnerability Summaries

### Tenable Nessus Vulnerability Summary

The Tenable Nessus tool, used for infrastructure and network vulnerability scanning, identified 88 vulnerabilities (31 Critical, 39 High, 16 Medium, and 2 Low) within ALERT assets (scan results from 12/07/2026 09:26:00 AM ET). For detailed information on Nessus vulnerabilities, please see the Nessus Vulnerability Instance Dashboard.

**ALERT: Scan results from 12/07/2026 09:26:00 AM ET**

**Outside Permitted Remediation Timeframes: 41 Vulnerabilities (provisional, legacy script classification)**

- **Responsibility of Application Team: 24 Vulnerabilities**
  - **18 Critical Severity Vulnerabilities:**
    - Apache Tomcat 10.1.0-M1 < 10.1.62 multiple vulnerabilities: 2 instances, first seen 11/22/2026.
    - Apache Tomcat 10.1.55 < 10.1.61 multiple vulnerabilities: 2 instances, first seen 10/24/2026.
      - As per the ALERT team, these vulnerabilities will be addressed in this release; pending verification through subsequent scanning.
    - Apache Tomcat 11.0.28 < 11.0.30 (CVE-2026-133325): 6 instances, first seen 11/22/2026.
      - As per the ALERT team, clustering is not enabled on its Apache Tomcat instances; the affected TLS-PSK clustering configuration is reportedly not utilized. Apache released 11.0.30 on 12/08/2026. Document applicability and verify final disposition.
    - Spring Framework header predicate bypass in WebFlux functional endpoints: 2 instances, first seen 08/30/2026.
    - Spring Framework SSE stream corruption: 2 instances, first seen 10/03/2026.
    - Spring Framework multiple vulnerabilities (6.2.x < 6.2.20 / 7.0.x < 7.0.8.1): 2 instances, first seen 08/30/2026.
    - Spring Framework multiple vulnerabilities (multi-branch signature): 2 instances, first seen 08/30/2026.
  - **4 High Severity Vulnerabilities:**
    - Spring Framework memory leak via SETUP frame in RSocketMessageHandler: 2 instances, first seen 08/30/2026.
    - Spring Framework maxPartSize ignored in PartEventHttpMessageReader: 2 instances, first seen 08/30/2026.
  - **2 Low Severity Vulnerabilities:**
    - Spring Framework response splitting: 2 instances, first seen 10/03/2026.
  - **Note for all 14 Spring findings:** As per the ALERT team, these vulnerabilities will be addressed in this release. The tested version is 7.0.9; verify remediation through subsequent scanning. Newer vendor CVEs are discussed in ISD Security Observations.
- **Responsibility of Platform Owner: 15 Vulnerabilities**
  - **4 Critical Severity Vulnerabilities:** OpenSSL 3.5.0 < 3.5.7 and < 3.5.8: 2 instances each, first seen 08/22/2026.
  - **10 High Severity Vulnerabilities:**
    - Command Path Injection: 2 instances, first seen 11/05/2026. As per the ALERT team, the team will investigate this finding to determine the required remediation. Request disposition and target date; validate plugin output and affected paths.
    - OpenSSL 1.0.2 patch-level findings (<1.0.2m, <1.0.2n, <1.0.2p, <1.0.2q, <1.0.2r, <1.0.2s): 6 instances (one per signature), first seen 08/22/2026 to 10/03/2026.
    - OpenSSL 3.5.0 < 3.5.9: 2 instances, first seen 10/03/2026.
  - **1 Medium Severity Vulnerability:** OpenSSL 3.2.0 < 3.2.6: 1 instance, first seen 08/22/2026.
  - **Note for all 13 OpenSSL findings:** The ALERT team previously attributed outstanding OpenSSL findings to Tanium updates and stated on 12/07/2026 that no further remediation updates had been received from Tanium. Verify the executable/library paths and vendor package ownership before applying this note to every occurrence. The platform owner should coordinate the approved package rollout or documented risk disposition.
- **Responsibility of FNS Infrastructure Team: 2 Vulnerabilities**
  - **2 Critical Severity Vulnerabilities:** OpenJDK multiple vulnerabilities (04/15/2025 and 07/15/2025 advisory groups), 1 instance each, first seen 11/08/2026.
    - As per the ALERT team, these findings were associated with JDK versions cached by SonarQube for scanning. The affected cached JDK versions were deleted on 12/07/2026. Remediation is reported by the team and remains pending verification through subsequent scanning.

**Within Permitted Remediation Timeframes: 47 Vulnerabilities (legacy script classification; provisional)**

- **Responsibility of Application Team: 20 Vulnerabilities**
  - **7 Critical:** Jenkins plugins (1), Node.js security update group (1), SQL Server Management Studio September 2026 (5).
  - **4 High:** Node.js security update groups (3), Visual Studio Tools for Applications elevation of privilege CVE-2025-29803 (1).
  - **9 Medium:** Node.js security update group (1), Tanium Client TAN-2026-116 (5), Tanium Client TAN-2026-086 (3).
- **Responsibility of Platform Owner: 20 Vulnerabilities**
  - **15 High:** OpenSSL 1.0.2/3.5.0 update groups (13), Tenable Nessus Agent (2).
  - **5 Medium:** VMware Tools signature bypass (VMSA-2026-0009), 5 occurrences.
- **Responsibility of FNS Infrastructure Team: 7 Vulnerabilities**
  - **6 High and 1 Medium:** OpenJDK quarterly update groups.

**Remediation timeframe note:** The 41/47 classification reflects the legacy script output and remains provisional pending application of the current departmental risk-based remediation criteria. The 88 occurrences are the historical 12/07/2026 scan total.

**KEV status update (12/08/2026):** No remaining KEVs were identified in the reviewed ALERT Nessus data, and tracked findings were reported as remediated during the Security Stack meeting. The specific affected instances and closure evidence have not been independently reconciled. The current Nessus, Wiz and CPOC-tracked findings remain subject to ISD validation.

### Invicti Vulnerability Summary

The Invicti tool, used for dynamic application security testing (DAST), identified 0 vulnerabilities within ALERT websites (as of 12/07/2026). For detailed information on vulnerabilities, please see the Invicti Vulnerability Instance Dashboard.

### SonarQube Vulnerability Summary

The SonarQube tool, used for static application security testing (SAST), identified 0 vulnerabilities within ALERT codebases (as of 12/07/2026). For detailed information on vulnerabilities, please see the SonarQube Dashboard. Security hotspot counts and final Production release candidate coverage have not been established from the supplied summary.

### Wiz Vulnerability Summary

ALERT-scoped Wiz vulnerability results are pending separate review. Wiz vulnerability data is not currently available in Splunk; a finding count and KEV status cannot be established from the supplied evidence.

## Detailed ISD Recommendation with Conditions

ISD recommends conditional approval with the following conditions:

- Prioritize and remediate outstanding vulnerabilities in accordance with current departmental vulnerability remediation guidance, including the applicable risk-based remediation timeframes under BOD 26-04.
- Verify remediation of the identified Apache Tomcat 10.1.x, Spring Framework, and OpenJDK findings through subsequent vulnerability scanning. Document the applicability and disposition of Apache Tomcat CVE-2026-133325 and evaluate the available 11.0.30 security update.
- Make certain that vulnerabilities are remediated within the permitted remediation timeframes going forward in accordance with [USDA Departmental Regulation (DR) 3530-006, Scanning and Remediation of Configuration and Patch Vulnerabilities](https://www.usda.gov/sites/default/files/documents/DR3530-006_Scan-Patch-Vuln_final-20190605.pdf) and [CISA BOD 26-04: Prioritizing Security Updates Based on Risk](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk).
- Coordinate with the responsible platform owner to investigate Command Path Injection findings and obtain remediation status and target dates for applicable Tanium-related OpenSSL findings. Address embedded dependencies through vendor-supported updates and document any authorized risk disposition.
- Immediately escalate any identified applicable KEVs to ISD and coordinate remediation with the responsible owner within mandated deadlines. Escalate public-facing assets with unresolved Critical or High KEVs past applicable deadlines for action in accordance with departmental guidance, including shutdown where required by the responsible authority. Perform forensic triage where required.

**Separate from the conditions of the CR recommendation:** retain the current approved SIA template's USDA/FNA requirements, including application-team Production outage notification through the project manager to FNA leadership, FNA DevOps Platform Security Compliance Requirements, USDA DR 3545-003 and DR 3580-004.

## Risk Management Summary

| Question | Response |
|---|---|
| Is the technical lead/project lead aware of potential security-related issues/challenges? | Yes (12/07 correspondence) |
| Have components and/or software been scanned for vulnerabilities / baseline compliance? | Yes (supplied Nessus, Invicti and SonarQube summaries); Wiz and UV/CPOC reconciliation pending; baseline compliance itself not separately established |
| Are there any known vulnerabilities based on the information provided in the change request? | Yes |
| Were any privacy/PII concerns identified based on the information provided in the change request? | No new concerns identified from supplied scope; verify with reviewer |
| Were any record management concerns identified based on the information provided in the change request? | No new concerns identified from supplied scope; verify with reviewer |

## Impacted NIST SP 800-53 Controls

| Control | Description | Status |
|---|---|---|
| RA-5 | Vulnerability Monitoring and Scanning | Review scoped Splunk/Nessus and separate Wiz data; reconcile with UV/CPOC tracking; verify remediation and disposition within applicable departmental timelines. |
| SI-2 | Flaw Remediation | Validate security upgrades, vendor-supported COTS remediation, applicable KEV deadlines and evidence of closure. Escalate deadline breaches in accordance with departmental guidance. |
| CM-3 (if reviewer requires) | Configuration Change Control | Validate tested software versions and configuration prior to deployment; retain change and testing evidence. |

RA-5 is consistent with the previous template; SI-2 and optional CM-3 are proposed based on the release scope, not confirmed changes to the SSP control implementation.

---

## Analyst Appendix (internal review only; not part of the proposed CCB-facing SIA)

### Detailed software security research (supporting evidence)

This change request includes the following software updates:

#### Apache Tomcat

- The previous UAT review confirmed Apache Tomcat 11.0.27, with a planned upgrade to 11.0.29. The current release notes specify Tomcat 11 without an exact patch version; the Production target is presumed to be 11.0.29 based on the prior correspondence and should be verified against deployment evidence. Nessus continues to report older 10.1.x components. Both 10.1.x and 11.0.x are supported branches; Apache does not publish a fixed EOL date for either in the reviewed version table. Tomcat 10.0.x reached EOL on 10/31/2022 and is a distinct branch.
- Nessus identifies four Critical occurrences associated with older Tomcat 10.1.x releases. The ALERT team stated these will be addressed in this release. Vendor and Tenable references identify the following relevant CVEs:
  - CVE-2026-101296: authentication bypass in certain JNDI realm configurations; fixed in 10.1.61 / 11.0.27.
  - CVE-2026-101356: HTTP/2 asynchronous request/response mix-up; fixed in 10.1.61 / 11.0.27.
  - CVE-2026-88041 and CVE-2026-93446: incomplete cleanup leading to cross-request trailer leakage and intermittent TLS 1.3 connection failure, respectively; addressed in the 10.1.61 advisory.
  - CVE-2026-106012 (dispatch authorization), CVE-2026-116830 (HTTP/2 DoS), CVE-2026-118028 (rewrite processing after redirect), and CVE-2026-117517 (incomplete open-redirect fix) are covered by the 10.1.62 / 11.0.29 advisories.
  - CVE-2026-95517 concerns deprecated EncryptInterceptor cluster encryption. Migration to TLS-based clustering rather than a version update alone is relevant if that feature is used.
- CVE-2026-133325 (Critical; Tenable plugin 383826) affects Tomcat 11.0.28 through 11.0.29, 10.1.62, and 9.0.124. Under the affected cluster TLS 1.3/TLS-PSK configuration, peer authentication is insufficient. Six Critical occurrences are reported by the current scan. The ALERT team confirmed on 12/07/2026 that clustering is not enabled on its Tomcat instances; therefore the vulnerable configuration is reportedly not utilized. The findings remain subject to documented applicability review and/or subsequent scanning.
- Apache publicly announced Tomcat **11.0.30 on 12/08/2026** (the documentation/changelog is dated 12/03/2026). This release addresses CVE-2026-133325 and is now the preferred security-fixed version on the 11.0.x branch. ISD recommends evaluating 11.0.30 for a tested release. The team's configuration statement supports non-applicability but does not confirm installation of the fixed version.

#### Spring Framework

- The ALERT team confirmed version 7.0.9 as its tested version and stated on 12/07/2026 that moving to 7.0.11 would require an additional patch release. The exact previously installed version is not established by the supplied materials. Version ranges in scanner signatures are not proof of the actual installed version.
- Spring Framework 7.0.x remains supported (OSS support through July 2027, subject to vendor policy). Older 5.3.x and 6.2.x branches reached the end of OSS support in August 2024 and June 2026 respectively; enterprise support may be available. Version 7.0.9 was published 08/20/2026 and is superseded by 7.0.11 on the same branch, published 11/19/2026. The 7.1.x feature branch is also available; a major/minor migration is not needed to obtain the 7.0.11 fixes.
- The current Nessus scan identifies 14 Spring Framework occurrences reported outside the legacy remediation timeframes (8 Critical, 4 High, 2 Low). The team states these will be addressed in this release. The following vendor CVEs map to named findings:
  - CVE-2026-47892: WebFlux functional endpoint header predicate bypass.
  - CVE-2026-47890 and CVE-2026-59313: corruption of Server-Sent Event streams under applicable rendering configurations; exact plugin/CVE mapping should be checked in the raw scan.
  - CVE-2026-47888: RSocket SETUP-frame memory leak.
  - CVE-2026-47885: failure to enforce the configured WebFlux multipart size limit in specific conditions.
  - CVE-2026-59314: HTTP response or multipart framing splitting associated with Content-Disposition handling.
  - All these vendor advisories list 7.0.9 as the OSS fixed release. For the two generic multiple-vulnerability plugin groups, retrieve the actual plugin IDs/CVE lists rather than assuming that every August advisory is a detected finding. Nessus severity and vendor CVE severity can differ; retain the scanner's reported severity in the vulnerability summary.
- Spring Framework 7.0.11 fixes the following 13 vendor-rated CVEs affecting 7.0.9, as documented in the [official release notes](https://github.com/spring-projects/spring-framework/releases/tag/v7.0.11). None of these 13 CVEs were listed in the [CISA KEV catalog, version 2026.12.08](https://raw.githubusercontent.com/cisagov/kev-data/develop/known_exploited_vulnerabilities.json), checked 12/09/2026. Catalog absence does not establish that exploitation has never occurred. These advisories are not additional confirmed Nessus occurrences; application applicability depends on the features and configuration in use.

| CVE | Vendor severity | Vulnerability | CISA KEV (12/08/2026 catalog) |
|---|---|---|---|
| [CVE-2026-59374](https://spring.io/security/cve-2026-59374/) | High | Indexed data binding restrictions bypass | Not listed |
| [CVE-2026-59389](https://spring.io/security/cve-2026-59389/) | Medium | Multipart part smuggling | Not listed |
| [CVE-2026-59390](https://spring.io/security/cve-2026-59390/) | Medium | Missing WebSocket origin validation | Not listed |
| [CVE-2026-59391](https://spring.io/security/cve-2026-59391/) | Medium | STOMP message smuggling | Not listed |
| [CVE-2026-59392](https://spring.io/security/cve-2026-59392/) | Medium | STOMP message disclosure via SockJS | Not listed |
| [CVE-2026-59393](https://spring.io/security/cve-2026-59393/) | Medium | Jaxb2Decoder memory limit bypass | Not listed |
| [CVE-2026-59394](https://spring.io/security/cve-2026-59394/) | Medium | Open redirect in UrlHandlerFilter | Not listed |
| [CVE-2026-59398](https://spring.io/security/cve-2026-59398/) | Medium | Parameter-based content negotiation DoS | Not listed |
| [CVE-2026-59418](https://spring.io/security/cve-2026-59418/) | Medium | WebFlux streaming text decoding DoS | Not listed |
| [CVE-2026-59419](https://spring.io/security/cve-2026-59419/) | Medium | HTTP client observation DoS | Not listed |
| [CVE-2026-59430](https://spring.io/security/cve-2026-59430/) | Medium | SpEL constructor/method restriction bypass through type conversion | Not listed |
| [CVE-2026-59431](https://spring.io/security/cve-2026-59431/) | Medium | SpEL collection selection DoS | Not listed |
| [CVE-2026-59429](https://spring.io/security/cve-2026-59429/) | Low | PathPattern DoS | Not listed |

- ISD recommends assessing applicable vulnerabilities in 7.0.9, prioritizing the High data-binding issue, and coordinating a tested upgrade to 7.0.11 or a later security-fixed 7.0.x release within applicable timelines. An additional patch release has not been scheduled in the supplied correspondence.

#### Microsoft OLE DB Driver for SQL Server

- ALT-4774 replaces SQL Server Native Client 11 (SQLNCLI11) connection managers and applicable SQL Server Agent jobs with the supported Microsoft OLE DB Driver. The previously confirmed target is 19.4.1.0. The exact legacy binary build remains unknown. Microsoft deprecated SNAC for application connectivity and no longer includes it in SQL Server 2022 or SSMS 19; limited component-specific support exceptions apply to SQL Server 2012-2019. The SQL Server 2012 product lifecycle is not automatically the lifecycle of every SQLNCLI11 redistribution.
- Microsoft OLE DB Driver 19 remains supported, with mainstream support ending 01/11/2028 and no extended support date currently listed (subject to the vendor's future SQL Server release policy). Version 19.4.1 was released 05/09/2025. The team previously explained that it was the latest release when its development effort began.
- Microsoft released [19.4.4 on 11/30/2026](https://learn.microsoft.com/en-us/sql/connect/oledb/release-notes-for-oledb-driver-for-sql-server#1944), including security fixes for parameter handling and server-response processing. Microsoft's release notes do not assign CVE IDs or severity ratings to these fixes; no matching public CVE advisory was identified in the 12/09/2026 review. Specific CVE remediation cannot be established without matching applicable vendor advisories. No current Nessus entry is specifically attributed to OLE DB in the supplied scan summary.
- The ALERT team stated on 12/07/2026 that 19.4.4 is not currently planned but can be tested and deployed later if required. ISD recommends evaluating the newer security-fixed release and validating database connectivity, authentication, encryption/certificate validation, and SSIS/SQL Agent compatibility during testing. The additional driver update is recommended for evaluation; no applicable mandatory remediation requirement for this driver has been established from the supplied evidence.

#### Application functionality and integration

- Validate that Terminal ID exclusions and CAD/CSR changes preserve reporting accuracy, authorized access, auditability, and the integrity of the underlying transaction data. Regression testing should include the shared STARS database views, multiple return reasons, and monthly activity totals. The supplied scope does not establish a new data category or authorization change.

### Required ISD actions before submission

- Review current ALERT-scoped Splunk/Nessus and Wiz results separately. Coordinate with UV to cross-reference applicable CVEs and asset identifiers against CPOC-tracked findings. Confirm the December 8 reported KEV status and associated closure evidence.
- Record new or unresolved applicable findings in VPMWG Microsoft Planner, including source identifiers, evidence, owner, public exposure, applicable deadline, outreach and remediation status. Continue daily status reporting and escalate deadline breaches.
- Apply the December 11 deadline only to specific findings confirmed to be subject to it. Do not assign a new blanket deadline, a CVE-2026-111497-specific condition, or an automatic rejection based on the supplied meeting notes. Reassess the recommendation if reconciliation reveals overdue applicable KEVs; public-facing overdue Critical or High KEVs require escalation under departmental shutdown guidance.
- Confirm the directive identifier, effective departmental guidance, controlling remediation clocks and risk attributes before labeling findings formally overdue. No live Wiz, CPOC or Planner evidence was available for this draft.
- Attach the original release notes and full scanner inventory in the approved system, preserving first-seen dates and individual findings as applicable. The notes use past-tense deployment language for December 14, which is still a future date at the time of review; confirm actual deployment and current CR metadata. Verify current leadership recipients and policy references.
- The earlier potential Node.js KEV concern is not an established outstanding ALERT finding following the scoped December 8 review. Obtain installed-version and CVE-level evidence if new findings are reported.


### Remediation matrix and script validation

The prior script output categorizes findings by the previous 14-day Critical and 30-day High/Medium/Low timelines. The supplied new table evaluates public exposure, KEV membership, adversary automatability, and technical impact. Its 16 combinations yield 3, 14 or 60 calendar days, or fix on system upgrade; specified three-day combinations additionally require forensic triage. Apply the table exactly as approved by the agency, alongside applicable KEV-specific requirements and exceptions. Record risk attributes per CVE/asset, source, applicable clock start, due date, and rationale. Do not derive public exposure or automatability solely from CVSS, and do not equate all scanner findings with unique CVEs. For multiple-CVE plugins, evaluate each applicable CVE and retain the earliest controlling deadline for the instance. Missing inputs require manual review, not a fabricated default. Until implementation and data coverage are confirmed, the reported 41/47 split is provisional. No script changes were made. Incorporate KEV catalog membership, exposure evidence, source-specific identifiers, risk attributes, governing clock and deadlines, and a manual-review state. The script should flag public-facing overdue Critical/High KEVs for escalation and support reconciliation with separately obtained Wiz data and VPMWG Planner records. Do not automatically assign all findings a December 11 deadline or implement a blanket rejection rule.

### Reviewer checklist

- Confirm current CR metadata, ATO, deployment date and final Production version inventory; the last exact Tomcat and driver targets were supplied in the UAT correspondence.
- Confirm whether the reviewer wants a deadline for the tested Spring patch and a specific disposition date for OpenSSL/Command Path Injection. No dates were promised by the team.
- Confirm approved risk-based deadline logic and current KEV status of each underlying CVE. Reconcile current Splunk/Nessus and separate Wiz results with UV and CPOC. Verify the December 8 reported KEV remediation, record Planner ticket/source identifiers and closure evidence where applicable, and confirm any specific December 11 deadlines. Escalate public-facing overdue Critical/High KEVs to the appropriate authority; no blanket CCB rejection criterion was established.
- Validate scan coverage, installed component paths and fresh post-change scan results; obtain evidence that clustering is disabled before closing the configuration-based finding.
- Verify SQLNCLI11 replacement and whether later OLE DB security fixes are applicable; do not claim a CVE was resolved without a matched legacy binary build.
- Verify that the earlier November scan (80 findings) and December scan (88 findings) have comparable scope before interpreting differences as remediation or new exposure.

### Evidence reviewed

- ALERT FY27 Release 1 release notes v1.0 dated 12/03/2026, supplied PDF pages 1-5; vulnerability summaries on PDF pages 6-7.
- Prior ALERT UAT SIA and application-team correspondence dated 11/17 and 11/18/2026.
- Application-team reply dated 12/07/2026, subject CR202612031432, describing expected Tomcat/Spring remediation, absent clustering, deleted cached JDKs, Command Path Injection investigation, no Tanium update and deferred additional Spring/OLE DB upgrades.
- Supplied risk-based remediation matrix screenshot. Current source code and complete per-instance scanner exports were not provided for this classification exercise.
- User-supplied Security Stack 12/08 meeting notes, including the ALERT KEV status, separate Wiz review requirement, UV/CPOC coordination, VPMWG Planner tracking and departmental escalation guidance. The notes contain a transcription caveat; independently verify the exact directive identifier and departmental thresholds before formal use. Live Wiz, Planner and CPOC records were not available for this revision.

### Public references (checked 12/09/2026)

- Apache Tomcat [supported versions](https://tomcat.apache.org/whichversion.html), [11.x security advisories](https://tomcat.apache.org/security-11.html), [10.x security advisories](https://tomcat.apache.org/security-10.html), [11.0.30 public release catalog](https://release-catalog.apache.org/tomcat/11.0.30/index.html), [CVE-2026-133325 original advisory](https://lists.apache.org/thread/b53dmjwf81667pw1r27zxx8s6hw71bdn).
- Tenable [plugin 367789](https://www.tenable.com/plugins/nessus/367789), [plugin 383821](https://www.tenable.com/plugins/nessus/383821), [plugin 383826](https://www.tenable.com/plugins/nessus/383826).
- Spring [framework versions](https://github.com/spring-projects/spring-framework/wiki/Spring-Framework-Versions), [release history](https://github.com/spring-projects/spring-framework/releases), [support policy](https://spring.io/blog/2025/02/13/support-policy-updates/), [security advisory index](https://spring.io/security/). Individual advisory URLs follow the form `https://spring.io/security/cve-2026-XXXXX/` for the cited identifiers.
- Microsoft [OLE DB release notes](https://learn.microsoft.com/en-us/sql/connect/oledb/release-notes-for-oledb-driver-for-sql-server), [support lifecycle](https://learn.microsoft.com/en-us/sql/connect/oledb/support-lifecycle), [SQL Server Native Client](https://learn.microsoft.com/en-us/sql/relational-databases/native-client/sql-server-native-client), [driver history](https://learn.microsoft.com/en-us/sql/connect/connect-history).
- CISA [BOD 26-04 announcement](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a), [directive](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), [KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- NIST [SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final).
