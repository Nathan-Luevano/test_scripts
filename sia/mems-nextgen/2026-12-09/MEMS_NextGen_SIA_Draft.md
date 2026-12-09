# MEMS NextGen Release 7.0 | Security Impact Analysis (SIA)

**Review date:** December 9, 2026  
**CR:** CR202612021629  
**Status:** Working draft for internal reviewer concurrence; not an approval or final agency record. Contains internal vulnerability and correspondence details. Handle in accordance with organizational information-handling requirements; do not upload to an unapproved repository or share externally.

## 1. CR Information

| Field | Details |
|---|---|
| Proposed Change Summary | MEMS NextGen Release 7.0 |
| Change Type | Release |
| Request Date | 12/02/2026 |
| Planned Deployment Date (Due Date) | 12/18/2026 |
| Current System Categorization Level | Moderate (prior SIA; verify current) |
| High Value Asset (HVA) | No (prior SIA; verify current) |
| ISD POC(s) for this SIA | Nathan Luevano |
| FISMA ATO Boundary | FNA AWSS (prior SIA; verify current) |
| ATO Expiration Date | 01/05/2029 (prior SIA; verify current) |

## 2. Description of Proposed Changes

MEMS NextGen Release 7.0 is a Production release that includes Spring Boot 4 upgrades for secondary applications, Lambda reporting and performance improvements, deprecated code cleanup, Java date library migration, Post Review search enhancements, repeat finding date display, MySQL upgrade, timeout and 30-minute idle message updates, Travel/Staff modal updates, and Apache Tomcat and ELK upgrades to address vulnerabilities.

Maintenance items identified in the supplied release notes:

| CR or Jira No. | Description |
|---|---|
| MEMSNG-7719 | Spring Boot 4 upgrade for secondary applications |
| MEMSNG-7743 | Apache Tomcat 10.1.60 |
| MEMSNG-7745 | ELK 9.5.5 |
| MEMSNG-7724 | Java date library migration |
| MEMSNG-7750 | Apache Tomcat 10.1.61 |
| MEMSNG-7752 | Apache Tomcat 10.1.62+ |
| MEMSNG-7753 | ELK 9.5.7+ |

Attach the official release notes in the authorized CR record. The supplied notes use past tense for production migration, whereas the CR lists 12/18/2026 as the planned deployment date. Confirm actual status before representing this change as deployed. The incremental versions may be intermediate work items, not the final versions for every component.

## 3. ISD Recommendation

**Conditionally Approve (proposed, pending reviewer concurrence and current evidence).**

## 4. ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

ISD has identified positive security impacts from this MEMS NextGen Release 7.0 change request through software upgrades intended to address existing vulnerabilities. There are outstanding vulnerabilities identified by the following vulnerability scanning tools: Tenable Nessus and Invicti. Review of current SonarQube and Wiz findings is pending.

## 5. ISD Security Observations

- **Apache Tomcat:** The release includes an upgrade to [10.1.62](https://tomcat.apache.org/security-10.html) or newer.
  - **Critical:** [CVE-2026-133325](https://tomcat.apache.org/security-10.html) affects [10.1.62](https://tomcat.apache.org/security-10.html) with TLS 1.3/TLS-PSK clustering. Apache recommends TLS 1.2 until [10.1.63](https://tomcat.apache.org/security-10.html) is released.
  - **Medium (Apache: Moderate):** [CVE-2026-95517](https://tomcat.apache.org/security-10.html) concerns the deprecated EncryptInterceptor; if used, migrate to vendor-supported TLS encryption.
  - **Review:** Confirm the final deployed version and whether the affected clustering features are enabled.

- **Elasticsearch (ELK):** The release includes an upgrade to [9.5.7](https://www.elastic.co/downloads/past-releases/elasticsearch-9-5-7) or newer.
  - **High:** [CVE-2026-114938](https://discuss.elastic.co/t/elasticsearch-logstash-8-19-26-9-4-10-9-5-7-and-elastic-cloud-enterprise-3-8-7-4-2-2-java4shell-cve-2026-114938-security-update-esa-2026-vpcg-q2wh/391703), Java4Shell, affects certain x86-64 systems running the vulnerable bundled JDK. Fixed in [9.5.7](https://www.elastic.co/downloads/past-releases/elasticsearch-9-5-7).
  - **Medium:** [CVE-2026-133891](https://discuss.elastic.co/t/elasticsearch-9-5-7-security-update-esa-2026-j72g-whpg/391844), field-level authorization bypass. Fixed in [9.5.7](https://www.elastic.co/downloads/past-releases/elasticsearch-9-5-7).
  - **Review:** Confirm the final Elasticsearch version and validate remediation through rescanning; verify other ELK component versions separately.

- **Spring Boot / Spring Security:** The release includes upgrades to [Spring Boot 4](https://docs.spring.io/spring-boot/4.0/system-requirements.html) for secondary applications.
  - **High:** [CVE-2026-59330](https://spring.io/security/cve-2026-59330/) (WebAuthn signature counter), [CVE-2026-59331](https://spring.io/security/cve-2026-59331/) (RSocket denial of service), and [CVE-2026-59333](https://spring.io/security/cve-2026-59333/) (IP/CIDR matching bypass; affects the 7.1 branch).
  - **Medium:** [CVE-2026-59273](https://spring.io/security/cve-2026-59273/) (conditional remote code execution).
  - **Low:** [CVE-2026-59329](https://spring.io/security/cve-2026-59329/) (username enumeration).
  - **Review:** Confirm an applicable patched Spring Security version, such as [7.0.9](https://spring.io/security/cve-2026-59273/) or [7.1.3](https://spring.io/security/cve-2026-59333/), and a Servlet 6.1-compatible container for Spring Boot 4 (e.g., [Tomcat 11](https://docs.spring.io/spring-boot/4.0/system-requirements.html)).

- **MySQL:** The change request includes a database upgrade.
  - **Review:** Confirm current and target versions to assess applicable security fixes.

- **Session Management:** The release includes timeout changes and a 30-minute idle notification.
  - **Review:** Verify that idle session termination and associated security controls remain effective.

## 6. Security Tool Vulnerability Summaries

### Tenable Nessus Vulnerability Summary

The Tenable Nessus tool, used for infrastructure and network vulnerability scanning, identified 334 vulnerabilities (49 Critical, 156 High, 103 Medium, and 26 Low) within MEMS NextGen assets (scan results from 12/06/2026 10:36:59 AM ET). For detailed information on Nessus vulnerabilities, please see the Nessus Vulnerability Instance Dashboard.

**Note on the Nessus Findings:** The application team stated that Release 7.0 includes Apache Tomcat and ELK upgrades intended to address the identified vulnerabilities. Remediation remains pending validation of the final deployed versions and subsequent scan results. The application team also confirmed that the Windows Server vulnerabilities are the responsibility of the ALF Platform Team and has requested its remediation plan. ISD coordinated with vulnerability management, who advised that the identified KEVs are not subject to the 12/11/2026 public-facing KEV remediation initiative. Existing applicable remediation requirements remain in effect.

**ALF-MEMSNG: Scan results from 12/06/2026 10:36:59 AM ET**

The following counts reproduce the supplied generator output, not a recalculation under BOD 26-04. Reconcile classifications and ownership against current source exports, CVE-level SSVC attributes, Wiz findings and CPOC/VPMWG tracking before issuing the SIA.

#### Outside Permitted Remediation Timeframes: 44 vulnerabilities (provisional)

| Responsible party (generator) | Critical | High | Medium | Low | Total |
|---|---:|---:|---:|---:|---:|
| Application Team | 18 | 11 | 15 | 0 | 44 |

**Critical (18):**

- Apache Tomcat 10.1.62 < 10.1.63: 4 instances, first seen 11/21/2026.
  - **Status note:** The application team stated that Release 7.0 includes Tomcat upgrades through 10.1.62+ (MEMSNG-7752). Confirm the final version and applicability of [CVE-2026-133325](https://nvd.nist.gov/vuln/detail/CVE-2026-133325); remediation has not been scan-verified.
- Elasticsearch 8.12.1 < 8.19.24 / 9.0.x < 9.4.9 / 9.5.x < 9.5.6 (ESA-2026-227): 5 instances, 11/06/2026. Vendor severity is High; retain scanner severity separately.
  - **Status note:** The application team stated that Release 7.0 includes an ELK upgrade to 9.5.7+ (MEMSNG-7753). This exceeds the listed 9.5.x fixed-version threshold; verification is pending deployment and rescanning.
- KB5099540, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (July 2026): 1 instance, 08/23/2026; scanner KEV due date 07/28/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending. UV advised that the identified KEVs do not fall under the December 11 public-facing initiative; this does not waive applicable remediation deadlines.
- KB5122882, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (September 2026): 1 instance, 09/13/2026; scanner KEV due date 09/22/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending. UV advised that the identified KEVs do not fall under the December 11 public-facing initiative; this does not waive applicable remediation deadlines.
- KB5126655, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (October 2026): 1 instance, 10/16/2026; scanner KEV due date 10/16/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending. UV advised that the identified KEVs do not fall under the December 11 public-facing initiative; this does not waive applicable remediation deadlines.
- KB5131090, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (November 2026): 1 instance, 11/13/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending.
- Node.js 22.x < 22.23.4 / 24.x < 24.22.1 / 26.x < 26.12.1 Multiple Vulnerabilities: 5 instances, 12/06/2026; scanner KEV due date 11/10/2026. Confirm exact underlying CVE(s), installed versions, runtime ownership and status.
  - **Status note:** No Node.js remediation commitment was identified in the supplied maintenance table or application team correspondence. Ownership, remediation status and completion date remain pending. UV advised that the identified KEVs do not fall under the December 11 public-facing initiative; other applicable deadlines remain in effect.

**High (11):**

- Elasticsearch 8.10.x < 8.19.24 / 9.0.x < 9.4.9 / 9.5.x < 9.5.6 DoS (ESA-2026-201): 5 instances, 11/06/2026.
  - **Status note:** The application team stated that Release 7.0 includes an ELK upgrade to 9.5.7+. This exceeds the listed 9.5.x fixed-version threshold; verification is pending deployment and rescanning.
- KB5087545, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (May 2026): 1 instance, 08/23/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending.
- KB5094128, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (June 2026): 1 instance, 08/23/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending.
- KB5120242, Windows Server 2022 / Azure Stack HCI 22H2 Security Update (August 2026): 1 instance, 08/23/2026; scanner KEV due date 08/25/2026.
  - **Application team update:** The application team stated that remediation of Windows Server vulnerabilities is the responsibility of the ALF team. The application team has contacted ALF for its remediation plan; status and specific remediation dates are pending. UV advised that the identified KEVs do not fall under the December 11 public-facing initiative; this does not waive applicable remediation deadlines.
- Node.js 24.x < 24.22.1 / 26.x < 26.12.1 TLS Certificate Hostname Bypass: 3 instances, 10/25/2026.
  - **Status note:** No specific Node.js remediation commitment was provided. Confirm the responsible owner, supported patched version and remediation date.

**Medium (15):**

- Elasticsearch information disclosure (ESA-2026-210): 5 instances, 11/06/2026.
  - **Status note:** The application team identified ELK 9.5.7+ as a Release 7.0 maintenance update. Expected remediation is subject to verification of the installed Elasticsearch version and subsequent scan results.
- Elasticsearch denial of service (ESA-2026-235): 5 instances, 11/06/2026.
  - **Status note:** The application team identified ELK 9.5.7+ as a Release 7.0 maintenance update. Expected remediation is subject to verification of the installed Elasticsearch version and subsequent scan results.
- Elasticsearch incorrect authorization (ESA-2026-209): 5 instances, 11/06/2026.
  - **Status note:** The application team identified ELK 9.5.7+ as a Release 7.0 maintenance update. Expected remediation is subject to verification of the installed Elasticsearch version and subsequent scan results.


**Ownership correction:** The seven Windows update occurrences above are assigned to the application team by the script, but the application team identified ALF as remediation owner. Confirm the owner for each finding against the asset inventory and update the grouping without changing severity/count totals. If all seven are confirmed ALF-owned, the provisional overdue responsibility split is 37 application/7 platform occurrences, pending confirmation of any additional ownership changes. Do not assume the Node.js owner based on other ALF-hosted applications.

#### Within Permitted Remediation Timeframes: 290 vulnerabilities (provisional)

| Responsible party (generator) | Critical | High | Medium | Low | Total |
|---|---:|---:|---:|---:|---:|
| Application Team | 31 | 123 | 88 | 26 | 268 |
| Platform Owner | 0 | 22 | 0 | 0 | 22 |
| Total | 31 | 145 | 88 | 26 | 290 |

**Application Team: Critical (31)**

| Finding | Instances | First seen | Remediation status / application team communication |
|---|---:|---|---|
| Amazon Linux 2023 bpftool/kernel/kernel-devel (ALAS2023-2026-3540) | 12 | 11/30/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 kernel6.12 packages (ALAS2023-2026-3574) | 2 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 perl-IO-Socket-SSL (ALAS2023-2026-3554) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Apache Tomcat 10.1.62 < 10.1.63 | 5 | 11/30/2026 | Application team stated Tomcat 10.1.62+ is planned; final fixed build and applicability pending. |

**Application Team: High (123)**

| Finding | Instances | First seen | Remediation status / application team communication |
|---|---:|---|---|
| Amazon Linux 2023 glibc packages (ALAS2023-2026-3571) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 gpgme packages (ALAS2023-2026-3527) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 ImageMagick packages (ALAS2023-2026-3557) | 1 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 krb5 packages (ALAS2023-2026-3525) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 lemon/sqlite/sqlite-analyzer (ALAS2023-2026-3573) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 OpenSSL packages (ALAS2023-2026-3560) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 pipewire packages (ALAS2023-2026-3543) | 2 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 ruby3.2 packages (ALAS2023-2026-3511) | 12 | 11/24/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 ruby4.0 packages (ALAS2023-2026-3510) | 4 | 11/24/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Elasticsearch (ESA-2026-cg7q-c6wj) | 5 | 12/06/2026 | Application team stated ELK 9.5.7+ is planned; validate exact fixed version for this advisory and rescan. |
| Node.js 22.x < 22.23.5 / 24.x < 24.22.3 / 26.x < 26.13.1 Multiple Vulnerabilities | 5 | 12/06/2026 | No specific remediation update provided; confirm ownership and patched version. |
| Node.js 24.x < 24.22.1 / 26.x < 26.12.1 TLS Certificate Hostname Bypass | 2 | 12/06/2026 | No specific remediation update provided; confirm ownership and patched version. |
| Node.js 24.x < 24.22.3 / 26.x < 26.13.1 Multiple Vulnerabilities | 5 | 12/06/2026 | No specific remediation update provided; confirm ownership and patched version. |
| Spring Security DoS | 9 | 12/03/2026 | Spring Boot 4 upgrade is planned for secondary applications; exact resolved Spring Security version and remediation of this finding are not confirmed. |
| Spring Security WebAuthn Signature Counter Check Failure | 9 | 12/03/2026 | Spring Boot 4 upgrade is planned for secondary applications; exact resolved Spring Security version and remediation of this finding are not confirmed. |
| Spring Security IP Address CIDR Matching Bypass | 9 | 12/03/2026 | Spring Boot 4 upgrade is planned for secondary applications; exact resolved Spring Security version and remediation of this finding are not confirmed. |

**Application Team: Medium (88)**

| Finding | Instances | First seen | Remediation status / application team communication |
|---|---:|---|---|
| Amazon Linux 2023 cargo/clippy/rust (ALAS2023-2026-3570) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 dbus packages (ALAS2023-2026-3576) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 libpng packages (ALAS2023-2026-3545) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 nginx packages (ALAS2023-2026-3534) | 8 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Amazon Linux 2023 python3 packages (ALAS2023-2026-3530) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Elasticsearch DoS (ESA-2026-776) | 5 | 11/27/2026 | Application team stated ELK 9.5.7+ is planned; validate exact fixed version for this advisory and rescan. |
| Elasticsearch DoS (ESA-2026-776w-pj56) | 2 | 12/06/2026 | Application team stated ELK 9.5.7+ is planned; validate exact fixed version for this advisory and rescan. |
| Elasticsearch DoS (ESA-2026-r2xp-mvhw) | 5 | 12/06/2026 | Application team stated ELK 9.5.7+ is planned; validate exact fixed version for this advisory and rescan. |
| Elasticsearch (ESA-2026-r5j9-vpcf) | 5 | 12/06/2026 | Application team stated ELK 9.5.7+ is planned; validate exact fixed version for this advisory and rescan. |
| Elasticsearch Incorrect Authorization (ESA-2026-j72g-whpg) | 5 | 12/06/2026 | Application team stated ELK 9.5.7+ is planned; validate exact fixed version for this advisory and rescan. |
| Spring Security RCE | 9 | 12/03/2026 | Spring Boot 4 upgrade is planned for secondary applications; exact resolved Spring Security version and remediation of this finding are not confirmed. |
| Tanium Client DoS (TAN-2026-116) | 1 | 11/24/2026 | No specific remediation update provided; verify owner and vendor-supported client patch availability. |

**Application Team: Low (26)**

| Finding | Instances | First seen | Remediation status / application team communication |
|---|---:|---|---|
| Amazon Linux 2023 libzstd packages (ALAS2023-2026-3572) | 12 | 12/06/2026 | No specific remediation update provided; retain for normal remediation tracking and verify owner. |
| Node.js Permission Model Bypass ([CVE-2026-106071](https://nvd.nist.gov/vuln/detail/CVE-2026-106071)) | 5 | 12/06/2026 | No specific remediation update provided; confirm ownership and patched version. |
| Spring Security Username Enumeration | 9 | 12/03/2026 | Spring Boot 4 upgrade is planned for secondary applications; exact resolved Spring Security version and remediation of this finding are not confirmed. |

**Platform Owner: High (22)**

| Finding | Instances | First seen | Remediation status / application team communication |
|---|---:|---|---|
| OpenSSL 1.0.2 < 1.0.2zt Multiple Vulnerabilities | 1 | 11/13/2026 | No specific remediation update provided; verify library path and whether vendor-bundled or OS-managed before assigning remediation. |
| OpenSSL 3.5.0 < 3.5.10 Multiple Vulnerabilities | 21 | 11/18/2026 | No specific remediation update provided; verify library path and whether vendor-bundled or OS-managed before assigning remediation. |


The table condenses package lists and some version signatures for readability. Retain full original plugin titles from the authorized export, especially the visually ambiguous Elastic advisory identifiers. Confirm platform versus application ownership before finalizing. In particular:

- Apache Tomcat 10.1.62 < 10.1.63: 5 additional occurrences, first seen 11/30/2026 (9 total across both groups).
- Spring Security: 9 occurrences each for DoS, WebAuthn counter validation, IP/CIDR matching bypass, RCE and username enumeration (45 across multiple plugin rows, not necessarily distinct hosts or CVEs). Verify dependencies and applicability.
- Node.js: additional multiple-vulnerability, TLS hostname bypass and permission-model findings are present. Reconcile installed release lines and newer December 9 fixes.
- Tanium Client TAN-2026-116: 1 Medium occurrence, first seen 11/24/2026. Vendor-provided updates exist; determine approved deployment status and owner.
- OpenSSL: 1 High occurrence for the 1.0.2 branch below 1.0.2zt and 21 High occurrences for the 3.5 branch below 3.5.10. The screenshots do not show library paths. Do not assume they are all embedded in Tanium. If plugin output confirms vendor-bundled libraries, coordinate the vendor-supported upgrade with the platform owner. If OS-managed, use supported distribution packages and account for backported fixes.

### Invicti Vulnerability Summary

The Invicti tool, used for dynamic application security testing (DAST), identified 1 vulnerability (1 Medium) within a MEMS NextGen website. For detailed information on Invicti vulnerabilities, please see the Invicti Vulnerability Instance Dashboard.

**ALF_MEMS_NextGen-INTEG: Scan results from 12/02/2026 05:02:00 PM ET**

Within Permitted Remediation Timeframes (generator classification): 1 vulnerability.

- Responsibility of Application Team: 1 Medium Severity Vulnerability: SSL Certificate Is About To Expire, 1 instance present since 12/02/2026.

**Application team update:** No specific certificate renewal update was provided in the supplied correspondence. Confirm certificate expiration and renewal status from the actual certificate/scan. A certificate can expire before a generic vulnerability SLA; renew before expiration. Do not add a special condition if routine renewal is already verified and timely.

### SonarQube Vulnerability Summary

ISD has not yet verified the current SonarQube scan results for MEMS NextGen codebases. [Replace with verified scan date, repository/branch, vulnerability and hotspot totals before issuance. Do not report zero based on an earlier SIA.]

### Wiz Vulnerability Review

ISD must review applicable Wiz vulnerability findings and reconcile them with the Tenable Nessus findings and vulnerabilities tracked by CPOC/VPMWG. Current Wiz results were not provided for this assessment. [Complete review in the authorized environment before issuance; document any additional findings and avoid double counting.]

### Microsoft Defender for Cloud (only if applicable)

No current Defender for Cloud results were supplied. MEMS NextGen is identified as ALF-hosted in the Nessus evidence. Include Defender results only if applicable to scoped Azure resources; do not add a zero-findings statement without evidence.

## 7. Detailed ISD Recommendation with Conditions

ISD recommends conditional approval with the following conditions:

- The application team must confirm the final Apache Tomcat, ELK and Spring Security versions and address applicable security findings. For [CVE-2026-133325](https://nvd.nist.gov/vuln/detail/CVE-2026-133325), confirm non-applicability, vendor-recommended mitigation, or deployment of a released fixed version within the applicable remediation deadline.
- The application team must coordinate with the ALF Platform Team and provide ISD/VPMWG with remediation status and specific remediation dates for outstanding Windows Server and Node.js KEVs, as applicable to the confirmed owners. Escalate any unmet mandatory deadline through the established vulnerability management process.
- Prioritize remediation of overdue vulnerabilities based on risk posed and severity. Remediate vulnerabilities within applicable USDA and CISA remediation timeframes, including the risk-based BOD 26-04 requirements as implemented by the Department.
- Validate remediation of vulnerabilities addressed by Release 7.0 through subsequent security scans or other ISD-approved verification.

Analyst note: These are draft conditions, not authorization to extend a mandatory deadline. Do not apply the 12/11 initiative deadline to these findings solely because they are KEVs. If updated evidence shows an unresolved applicable high-risk deadline, consult the reviewer/VPMWG and reassess conditional approval versus deferral. An internal reporting deadline, if required, should be set by the reviewer, not invented in this draft.

## 8. Separate USDA and FNA Requirements

Retain the approved template language separate from the CR conditions:

- Application teams should notify their Project Manager to inform FNA leadership of any outages occurring in Production environments. Use the current approved leadership notification list.
- FNA DevOps Platform Security Compliance Requirements.
- USDA DR 3545-003: Suitability Requirements Permitting Personnel Access to Information Systems.
- USDA DR 3580-004: Securing Remote Access to USDA Information Systems and Client Devices.

Verify current template version and leadership contacts; do not copy obsolete names.

## 9. Risk Management Summary

| Template question | Proposed answer |
|---|---|
| Is the technical lead/project lead aware of potential security-related issues/challenges? | Yes, based on supplied correspondence. |
| Have components and/or software been scanned for vulnerabilities/baseline compliance? | Yes, Nessus and Invicti evidence exists; verify SonarQube/Wiz coverage and applicable baseline compliance. |
| Are there any known vulnerabilities based on the information provided in the change request? | Yes. |
| Were any privacy/PII concerns identified based on the information provided in the change request? | No specific new concerns identified in the supplied scope; verify whether reporting/search changes alter data handling. |
| Were any record management concerns identified based on the information provided in the change request? | No specific concerns identified in the supplied scope; verify that reporting and data changes do not alter retention/disposition. |

## 10. Impacted NIST SP 800-53 Controls

| NIST 800-53 Control | Description | Status |
|---|---|---|
| Risk Assessment (RA-5) | Vulnerability Monitoring and Scanning | Remediate and validate findings within applicable USDA/CISA risk-based timeframes. |

RA-5 is consistent with prior release SIAs. Consider SI-2 (Flaw Remediation), AC-12 (Session Termination) or SC-23 (Session Authenticity) only if the reviewer determines the change actually affects the associated control implementation. Do not treat all relevant security considerations as confirmed SSP control changes.

---

## Analyst appendix: research, decisions and final checks (not part of the formal SIA)

### A. Public vendor research, checked 12/09/2026

| Component | Verified public research | SIA implication |
|---|---|---|
| Tomcat | Apache lists 10.1.62 as released 11/16/2026 and 10.1.63 as not yet released. [CVE-2026-133325](https://nvd.nist.gov/vuln/detail/CVE-2026-133325) (Critical) concerns TLS 1.3/TLS-PSK clustering. [CVE-2026-95517](https://nvd.nist.gov/vuln/detail/CVE-2026-95517) concerns deprecated EncryptInterceptor and is not corrected merely by a version upgrade. | Confirm exact build and affected clustering configuration. Do not mandate an unreleased version by the deployment date; use vendor-approved interim mitigation if applicable and track fixed release. |
| Elasticsearch | Vendor ESA-2026-227 (High 7.4) and ESA-2026-201 (High 7.5) are fixed in 8.19.24/9.4.9/9.5.6. 9.5.7 contains additional fixes. ESA-2026-j72g-whpg/[CVE-2026-133891](https://nvd.nist.gov/vuln/detail/CVE-2026-133891) addresses field authorization on columnar geo_shape data. ESA-2026-vpcg-q2wh covers the bundled-JDK Java4Shell vulnerability on applicable platforms. Elastic lists 9.6.0 released 12/07/2026. | 9.5.7 is a reasonable minimum for the reviewed 9.5.x thresholds. No need to insist on a minor-version jump solely because 9.6.0 is newer; confirm supported patched release and actual affected components. |
| Spring Boot | Spring published Boot 4.0.10 and 4.1.3 on 11/20/2026 and 4.2.0 on 11/19/2026. | Exact branch is unspecified. Confirm dependency tree/BOM, not just the parent version; verify compatible Servlet 6.1 containers and patched Spring Security and Framework versions. |
| Spring Security | 11/19 advisories include [CVE-2026-59330](https://nvd.nist.gov/vuln/detail/CVE-2026-59330) (High), [CVE-2026-59333](https://nvd.nist.gov/vuln/detail/CVE-2026-59333) (High, 7.1 only), [CVE-2026-59273](https://nvd.nist.gov/vuln/detail/CVE-2026-59273) (Medium), [CVE-2026-59331](https://nvd.nist.gov/vuln/detail/CVE-2026-59331), [CVE-2026-59329](https://nvd.nist.gov/vuln/detail/CVE-2026-59329) and [CVE-2026-59400](https://nvd.nist.gov/vuln/detail/CVE-2026-59400). Vendor lists 7.0.9 and 7.1.3 as OSS fixes for applicable advisories; 7.0.8.1 and 7.1.2.1 are enterprise-only fixes. | Confirm actual available fixed version for the selected support channel and current deployment. Scanner severity and vendor severity are not interchangeable. |
| Node.js | October 21 fixes for [CVE-2026-111497](https://nvd.nist.gov/vuln/detail/CVE-2026-111497) include 22.23.4, 24.22.1 and 26.12.1. November 11 further security fixes include 22.23.5, 24.22.3 and 26.13.1. December 9 advisory links new versions 22.24.0, 24.24.0 and 26.15.0 and lists High-severity issues. | Prefer latest tested patched build in the supported branch, including current security release, where applicable. Verify build vs runtime paths and owner. Do not claim the release fixes Node.js unless confirmed. |
| Tanium | TAN-2026-116 / [CVE-2026-108323](https://nvd.nist.gov/vuln/detail/CVE-2026-108323) (Medium) vendor advisory identifies fixed 7.7.3.8351, 7.8.2.1263, 7.8.4.1399 or later in matching lines. | This is a separate client flaw; do not automatically group it with embedded OpenSSL. Approved vendor package availability must be checked. |
| OpenSSL | 3.5.10 security patch published 12/01/2026; 3.5 LTS supported through 04/08/2030. 1.0.2 is an extended-support legacy line. | Verify product/library paths, vendor-supported package or distribution backports. Do not replace embedded dependencies independently. |
| Windows Server | Microsoft updates are typically cumulative within the relevant servicing branch. | Confirm affected host/OS build and supersedence using MSRC and scan evidence. Do not treat seven plugin rows as seven unique hosts or assume each KB requires a separate install. |

Public references:

- Apache Tomcat: https://tomcat.apache.org/security-10.html ; https://release-catalog.apache.org/tomcat/index.html ; https://www.tenable.com/plugins/nessus/383822
- Elastic: https://discuss.elastic.co/t/elasticsearch-8-19-24-9-4-9-9-5-6-security-update-esa-2026-227/391364 ; https://discuss.elastic.co/t/elasticsearch-8-19-24-9-4-9-9-5-6-security-update-esa-2026-201/391356 ; https://discuss.elastic.co/t/elasticsearch-9-5-7-security-update-esa-2026-j72g-whpg/391844 ; https://discuss.elastic.co/t/elasticsearch-logstash-8-19-26-9-4-10-9-5-7-and-elastic-cloud-enterprise-3-8-7-4-2-2-java4shell-cve-2026-114938-security-update-esa-2026-vpcg-q2wh/391703 ; https://www.elastic.co/downloads/past-releases?product=elasticsearch
- Spring Boot: https://spring.io/blog/2026/11/20/spring-boot-4-0-10-available-now/ ; https://spring.io/blog/2026/11/20/spring-boot-4-1-3-available-now/ ; https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/ ; https://docs.spring.io/spring-boot/4.0/system-requirements.html ; https://docs.spring.io/spring-boot/4.0/appendix/dependency-versions/index.html
- Spring Security: https://spring.io/security/cve-2026-59330/ ; https://spring.io/security/cve-2026-59333/ ; https://spring.io/security/cve-2026-59273/ ; https://spring.io/security/cve-2026-59331/ ; https://spring.io/security/cve-2026-59329/ ; https://spring.io/security/cve-2026-59400/
- Node.js: https://nodejs.org/en/blog/vulnerability/october-2026-security-releases ; https://nodejs.org/en/blog/vulnerability/november-2026-security-releases/ ; https://nodejs.org/en/blog/vulnerability/december-2026-security-releases
- Tanium: https://security.tanium.com/TAN-2026-116/ ; https://www.tenable.com/plugins/nessus/384532
- OpenSSL: https://www.openssl-library.org/news/openssl-3.5-notes/ ; https://www.openssl-library.org/source/
- Microsoft: https://msrc.microsoft.com/update-guide (individual KB-to-CVE mappings not independently verified)
- CISA: https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a ; https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk ; https://www.cisa.gov/known-exploited-vulnerabilities-catalog ; https://certcc.github.io/SSVC/howto/cisa_response/
- NIST: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

### B. Remediation script and BOD 26-04

The 12/06 scan output identifies five KEV-tagged plugin categories totaling nine occurrences: three Critical Windows categories (three occurrences), one High Windows category (one occurrence), and one Critical Node.js category (five occurrences). These are not nine unique CVEs or assets. Their displayed historical due dates precede the scan date. UV's clarification excludes them from the specific 12/11 public-facing initiative, not from risk-based timelines or other applicable mandates.

For internal KEVs, the supplied SSVC matrix specifies 14 days except when both automatable and total technical impact are true, which requires 3 calendar days plus forensic triage. The other matrix outcomes are 3 days, 14 days, 60 days or fix on system upgrade. Public exposure, KEV membership, automatability and technical impact all matter. Critical/High CVSS alone cannot determine the tier. The public directive text (accessed via a mirror after direct page access failed) specifies a clock based on KEV listing or agency enumeration and CDM dashboard update, whichever is earlier; confirm departmental implementation, transition provisions, and exact source timestamps with UV before calculating due dates. Do not substitute scanner first-seen date for the governing clock. Use the earliest applicable obligation and retain evidence for multi-CVE plugins. Unknown inputs require manual review, not automatic within-SLA status.

Script change requirements: capture CVE-level KEV status and dates, verified exposure, automatability, technical impact, CDM evidence, applicable waiver/exception, owner, governing deadline, triage requirement, and calculation provenance. Recompute by asset/CVE; preserve occurrence counts separately. Keep legacy classification only as provisional until the approved policy is validated. Wiz and Splunk results need reconciliation, not a blind sum. No script was modified as part of this drafting task.

### C. Communications and outstanding questions

1. ALF remediation plan: application team confirmed ownership of Windows Server findings and requested plan on 12/07. Obtain specific status/dates, verify underlying KB supersedence and affected assets, and confirm Node.js ownership. No need to ask again about Windows responsibility.
2. Application release: team provided draft release notes and listed Tomcat/ELK maintenance work. Confirm final versions and Tomcat clustering applicability; do not ask again whether these upgrades are planned. Confirm exact Spring dependencies because current notes only name the major version.
3. Vulnerability management: UV confirmed none of the listed KEVs fall under the 12/11 public-facing initiative. Confirm per-CVE risk-based deadlines and cross-reference with CPOC/VPMWG, and review Wiz before finalizing. No need to ask UV the same public-facing question again unless new evidence emerges.
4. Verify current SonarQube, certificate expiration, deployment status, prior ATO metadata and privacy/records considerations before issuance.

Optional concise follow-up:

Hi All,

Thank you for the updates and release notes. Could you please provide the ALF remediation plan and expected completion dates once available, including whether ALF will also be addressing the outstanding Node.js findings? Additionally, could you confirm the final Tomcat, Spring Boot/Spring Security and MySQL versions planned for Release 7.0, including the servlet container used by the Spring Boot 4 secondary applications? For Tomcat 10.1.62, please confirm whether the affected TLS 1.3/TLS-PSK clustering configuration is used.

Thank you!

### D. Final review checklist

- [ ] Current CR metadata, actual deployment status and final software versions verified.
- [ ] Nessus totals and ownership reconciled against source export and risk-based SLA.
- [ ] CPOC/VPMWG tracking and Wiz results reviewed; current SonarQube results inserted.
- [ ] Applicable KEVs and mandatory deadlines resolved or escalated to authorized reviewer.
- [ ] Conditions are measurable, applicable and consistent with departmental policy.
- [ ] Approved template, leadership notification language and control mapping verified.
- [ ] Reviewer concurrence obtained; store final SIA and supporting evidence in approved environment only.

Evidence basis: user-supplied CR screenshot, December 6 Nessus summary screenshots, December 2 Invicti screenshot, supplied release maintenance table, application team correspondence and UV Teams response. The complete machine-readable exports, latest Wiz/SonarQube results and complete official release notes were not available for independent review. Prior metadata is not current authorization evidence. All application-specific statements are draft descriptions based on these supplied materials, not independently verified live system results.
