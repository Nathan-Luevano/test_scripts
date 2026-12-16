**Security Impact Analysis**

ALF-SPW Release 6.5 \| Final reviewer draft

CR202612040855 • Planned deployment: 12/18/2026 • Updated: 12/16/2026

# 1. Proposed Change Summary

SPW Release 6.5

# 2. Description of Proposed Changes

SPW Release 6.5 is a maintenance release that includes software upgrades to MediaWiki, PHP, and Matomo to address security vulnerabilities and maintain application functionality. Retain the official release notes as an attachment.

| Software        | Target version                       |
|-----------------|--------------------------------------|
| MediaWiki       | 1.43.11                              |
| PHP             | 8.2.35                               |
| Matomo          | 5.14.3                               |
| AWS RDS (MySQL) | 8.4.9 (not identified as an upgrade) |

# 3. ISD Recommendation

**Conditionally Approve**

# 4. ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

ISD has identified positive security impacts from this SPW Release 6.5 change request due to software upgrades addressing security vulnerabilities. However, outstanding security vulnerabilities remain associated with the proposed software versions. There are also outstanding vulnerabilities identified by the following vulnerability scanning tool(s): Tenable Nessus and Invicti.

# 5. ISD Security Observations

Research current as of 12/16/2026. Exact pre-upgrade versions were not provided in the application team's response; therefore, cumulative remediation from the currently deployed versions cannot yet be determined. The following distinguishes fixes delivered by the target release itself from vulnerabilities addressed in subsequent releases.

- **MediaWiki [1.43.11](https://lists.wikimedia.org/hyperkitty/list/mediawiki-l@lists.wikimedia.org/thread/GOJYG2VXRJOF427HW4ZMWMWA77BHG7AQ/)**
  - Version [1.43.11](https://lists.wikimedia.org/hyperkitty/list/mediawiki-l@lists.wikimedia.org/thread/GOJYG2VXRJOF427HW4ZMWMWA77BHG7AQ/) was released on 10/03/2026 as a maintenance release addressing backport issues. No CVE-specific fixes were identified in its release announcement. Earlier security fixes are cumulative, but their relevance depends on the currently deployed version.
  - MediaWiki 1.43 is an LTS branch supported through December 2027 ([support lifecycle](https://www.mediawiki.org/wiki/Version_lifecycle/en)). The latest patch in this branch is [1.43.14](https://lists.wikimedia.org/hyperkitty/list/mediawiki-l@lists.wikimedia.org/thread/A652ML3CXZPCBHG4WWUS5R3OXLAXK4V2/), released on 12/15/2026. The latest stable LTS branch is [1.47.1](https://www.mediawiki.org/wiki/Release_notes/1.47), supported through November 2029.
  - **Vulnerabilities remaining in the proposed 1.43.11 release and addressed by upgrading to 1.43.14:**
    - Fixed in [1.43.12](https://lists.wikimedia.org/hyperkitty/list/mediawiki-announce@lists.wikimedia.org/thread/LHSEHQXIZ6RE63D7NIOEREQXB26JJLLE/), released 11/20/2026 (selected core findings; Wikimedia CNA severity as indexed in the [CVE records](https://cve.publicdato.com/vendor/wikimedia-foundation/mediawiki)):
      - **High (8.7):** [CVE-2026-132670](https://www.cve.org/CVERecord?id=CVE-2026-132670): authorization bypass.
      - **High (8.7):** [CVE-2026-132736](https://www.cve.org/CVERecord?id=CVE-2026-132736): unauthorized information disclosure.
      - **Medium (6.9):** [CVE-2026-132706](https://www.cve.org/CVERecord?id=CVE-2026-132706): information disclosure.
      - **Medium (6.9):** [CVE-2026-132714](https://www.cve.org/CVERecord?id=CVE-2026-132714): information disclosure.
      - **Medium (6.5):** [CVE-2026-132672](https://www.cve.org/CVERecord?id=CVE-2026-132672): denial of service.
      - **Medium (6.5):** [CVE-2026-132674](https://www.cve.org/CVERecord?id=CVE-2026-132674): denial of service.
      - **Medium (5.3):** [CVE-2026-132712](https://www.cve.org/CVERecord?id=CVE-2026-132712): unsafe CSS validation (Parsoid; confirm component applicability).
      - **Medium (5.3):** [CVE-2026-132719](https://www.cve.org/CVERecord?id=CVE-2026-132719): cross-site scripting.
      - **Medium (5.1):** [CVE-2026-132657](https://www.cve.org/CVERecord?id=CVE-2026-132657): open redirect.
      - **Medium (5.1):** [CVE-2026-132707](https://www.cve.org/CVERecord?id=CVE-2026-132707): cross-site scripting (confirm component applicability).
      - **Medium (4.3):** [CVE-2026-132673](https://www.cve.org/CVERecord?id=CVE-2026-132673): improper access control.
    - [1.43.13](https://lists.wikimedia.org/hyperkitty/list/mediawiki-announce@lists.wikimedia.org/thread/YEAFCPQUOOS2IVKQICKY3QMSDRBOYJGQ/) was released on 11/30/2026 as a maintenance release.
    - [1.43.14](https://lists.wikimedia.org/hyperkitty/list/mediawiki-l@lists.wikimedia.org/thread/A652ML3CXZPCBHG4WWUS5R3OXLAXK4V2/) adds further security fixes, including the following (severity not independently verified; do not infer a CVSS rating):
      - [CVE-2026-151259](https://www.cve.org/CVERecord?id=CVE-2026-151259): upload authorization.
      - [CVE-2026-151274](https://www.cve.org/CVERecord?id=CVE-2026-151274): resource consumption.
      - [CVE-2026-151278](https://www.cve.org/CVERecord?id=CVE-2026-151278): access restrictions on sensitive pages.
      - [CVE-2026-151279](https://www.cve.org/CVERecord?id=CVE-2026-151279): cross-site scripting.
      - [CVE-2026-151280](https://www.cve.org/CVERecord?id=CVE-2026-151280): information disclosure.
  - The application team stated that incorporating 1.43.14 into the December 18 deployment is not feasible due to implementation, testing, and UAT requirements. The team plans to implement the latest stable version during its Q2 maintenance release.
  - ISD recommends upgrading to at least [1.43.14](https://lists.wikimedia.org/hyperkitty/list/mediawiki-l@lists.wikimedia.org/thread/A652ML3CXZPCBHG4WWUS5R3OXLAXK4V2/) within applicable remediation timeframes and evaluating [1.47.1](https://www.mediawiki.org/wiki/Release_notes/1.47) for longer-term support. Confirm installed extensions and applicable fixes; the Q2 schedule is not an approved remediation exception. See the supplemental advisory inventory in Section 10.

- **PHP [8.2.35](https://www.php.net/ChangeLog-8.php#8.2.35)**
  - The October 2026 security release addresses the following two **Critical (CVSS v4.0 9.2)** vulnerabilities, both in the [CISA KEV Catalog](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/4309083):
    - [CVE-2026-109618](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w): remote code execution (RCE) through memory corruption.
    - [CVE-2026-109619](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp): RCE through stale request state.
  - The application team reported these two vulnerabilities were addressed. Actual deployed runtime and remediation evidence remain subject to verification.
  - **Vulnerabilities remaining in 8.2.35 and remediated in [8.2.36](https://www.php.net/ChangeLog-8.php#8.2.36)** (11/19/2026; [PHP changelog](https://www.php.net/ChangeLog-8.php#8.2.36), [University of Michigan advisory](https://safecomputing.umich.edu/security-alerts/prepare-update-php-multiple-critical-flaws), and [AWS bulletin](https://aws.amazon.com/security/security-bulletins/2026-190-aws/)):
    - **Critical (9.2):** [CVE-2026-129289](https://github.com/php/php-src/security/advisories/GHSA-qc49-hpvq-g2w6): PHP-FPM request smuggling and potential RCE.
    - **Critical (9.2):** [CVE-2026-129496](https://github.com/php/php-src/security/advisories/GHSA-gr4f-wgx5-jpfv): timezone cache memory corruption and potential RCE.
    - **Critical (9.2):** [CVE-2026-126714](https://github.com/php/php-src/security/advisories/GHSA-fm2m-fjf5-v3cp): session corruption and potential RCE.
    - **Critical (9.2):** [CVE-2026-115560](https://github.com/php/php-src/security/advisories/GHSA-658j-r8rw-q6mx): session serialization mismatch and potential RCE.
    - **High (8.8):** [CVE-2026-129291](https://github.com/php/php-src/security/advisories/GHSA-jm4m-qfqx-967m): local privilege escalation.
    - **High (8.2):** [CVE-2026-128064](https://github.com/php/php-src/security/advisories/GHSA-f6gg-rchx-xw8j): plaintext data exposure.
    - **High (7.7):** [CVE-2026-128090](https://github.com/php/php-src/security/advisories/GHSA-68fq-fh7h-f8gr): PHAR signature verification bypass.
    - **Medium (6.9):** [CVE-2026-129538](https://github.com/php/php-src/security/advisories/GHSA-5j3f-64r7-f564): CGI out-of-bounds memory access.
    - **Medium (5.3):** [CVE-2026-129292](https://github.com/php/php-src/security/advisories/GHSA-3mg3-cr28-46gc): PHP-FPM cross-site scripting.
    - **Medium:** [CVE-2026-129506](https://github.com/php/php-src/security/advisories/GHSA-4646-p932-gw34): SOAP use-after-free ([Zend severity](https://www.zend.com/php-security-center/CVE-2026-129506)).
    - **Medium:** [CVE-2026-15353](https://github.com/php/php-src/security/advisories/GHSA-q23r-hr55-xmpg): SOAP information disclosure ([Zend severity](https://www.zend.com/php-security-center/CVE-2026-15353)).
  - PHP 8.2 reaches upstream end of life on 12/31/2026. [8.2.36](https://www.php.net/ChangeLog-8.php#8.2.36) is the latest published patch on that branch; the latest stable upstream release is [8.6.0](https://www.php.net/releases/), released 11/19/2026, with security support through 12/31/2030. See [PHP supported versions](https://www.php.net/supported-versions.php).
  - ISD recommends at least 8.2.36 immediately (or a documented equivalent vendor patch), followed by migration to a compatible supported branch before end of life. Evaluate [8.3.37](https://www.php.net/ChangeLog-8.php#8.3.37) (security support through 12/31/2027) or [8.4.28](https://www.php.net/ChangeLog-8.php#8.4.28) (through 12/31/2028), as appropriate, using the [MediaWiki PHP compatibility policy](https://www.mediawiki.org/wiki/Support_policy_for_PHP/Tables) and Matomo requirements. Do not assume the newest major/minor release is compatible.
  - No reason for retaining 8.2.35 instead of 8.2.36, or a supported-branch migration plan, was provided. The team should confirm its runtime, target version, patch status, and migration schedule. The November advisories are not all applicable to every PHP branch or configuration; the above list follows the 8.2.36 changelog.

- **Matomo [5.14.3](https://matomo.org/changelog/matomo-5-14-3/)**
  - Released on 11/16/2026 as a general maintenance release. No specific CVE fixes are identified in the published notes. [5.14.2](https://matomo.org/changelog/matomo-5-14-2/) includes a notice about PHP security vulnerabilities, which should not be mistaken for a fix to the PHP runtime itself.
  - **Security fixes remaining:** [5.14.4](https://matomo.org/changelog/matomo-5-14-4/), released on 12/15/2026, contains additional security improvements. Its public notes do not identify corresponding CVEs or severity scores; these cannot be reliably attributed to 5.14.3 by CVE identifier.
  - The newest stable major release identified is [6.0.1](https://fr.matomo.org/changelog/matomo-6-0-1/), released on 12/16/2026, following [6.0.0](https://matomo.org/changelog/matomo-6-0-0/). The vendor [release archive](https://builds.matomo.org/) confirms availability. A fixed upstream EOL date for either branch was not established from the reviewed sources.
  - ISD recommends upgrading to 5.14.4 within applicable remediation timeframes and evaluating 6.0.1 following compatibility testing. No reason for selecting 5.14.3 over the newer patch or a major-version migration plan has been provided.

- **AWS RDS (MySQL) [8.4.9](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MySQL.Concepts.VersionMgmt.html)**
  - Listed in the release documentation but not identified as an upgrade. No change-specific CVE remediation is attributed to this component. Confirm whether the database version is unchanged; if it is being upgraded, assess the exact source and target versions against the AWS RDS release notes and applicable Oracle advisories.

# 6. Security Tool Vulnerability Summaries

## Tenable Nessus Vulnerability Summary

Retain the existing generated scan summary, dates, and vulnerability counts. Insert the following notes beneath the corresponding outside-remediation findings:

**1 Critical: Amazon Linux 2023 mariadb-connector-c**

The application team stated that they are coordinating with ISD to investigate and address this finding, which may be associated with older package versions retained following DNF updates. Remediation status is pending validation.

**6 High: acl, graphite2, lcms2, libde265 (two findings), policycoreutils**

The application team stated that they are coordinating with ISD to investigate and address these findings, which may be associated with older package versions retained following DNF updates. Remediation status is pending validation.

**2 Medium: libgcrypt and libXpm**

The application team stated that they are coordinating with ISD to investigate and address these findings. Remediation status is pending validation.

**15 High: OpenSSL versions prior to 3.5.10**

As per the application team, these vulnerabilities were remediated on 12/15/2026. Remediation is pending verification through subsequent vulnerability scan results.

# 6. Security Tool Vulnerability Summaries (continued)

## Invicti Vulnerability Summary

Retain the existing generated summary. Add the following note beneath the High severity out-of-date Moment.js finding:

The application team has reached out to the appropriate ISD point of contact requesting an update regarding this finding. Remediation status and the planned corrective action are pending confirmation.

## SonarQube Vulnerability Summary

Retain the existing summary reporting zero identified vulnerabilities, subject to confirmation that the scan covers the applicable codebase and release.

# 7. Detailed ISD Recommendation with Conditions

ISD recommends conditional approval with the following conditions:

- The application team must address applicable MediaWiki and Matomo security vulnerabilities within permitted remediation timeframes.

- The application team must remediate applicable November PHP vulnerabilities using PHP 8.2.36 or a documented equivalent vendor patch within applicable remediation timeframes, and migrate to a compatible supported PHP branch by 12/31/2026 or document applicable extended vendor security support.

- The application team must coordinate with ISD to validate the outstanding Amazon Linux package findings and provide remediation status and planned remediation dates for any remaining applicable vulnerabilities.

- The application team must provide ISD with an update and planned remediation date for the outstanding High severity Invicti Moment.js finding.

- Prioritize the delayed remediation of overdue vulnerabilities based on risk posed and severity score.

- Remediate vulnerabilities within applicable remediation timeframes in accordance with USDA Departmental Regulation (DR) 3530-006, Scanning and Remediation of Configuration and Patch Vulnerabilities, and applicable departmental vulnerability remediation guidance.

# 8. Risk Management Summary

| Question                                                                  | Response |
|---------------------------------------------------------------------------|----------|
| Is the technical/project lead aware of potential security-related issues? | Yes      |
| Have components and/or software been scanned?                             | Yes      |
| Are there known vulnerabilities?                                          | Yes      |
| Were privacy/PII concerns identified from the change request?             | No       |
| Were records management concerns identified from the change request?      | No       |

# 9. Impacted NIST SP 800-53 Controls

| Control | Description                           | Status                                                           |
|---------|---------------------------------------|------------------------------------------------------------------|
| RA-5    | Vulnerability Monitoring and Scanning | Remediate findings within applicable timeframes.                 |
| SI-2    | Flaw Remediation                      | Maintain supported versions and apply required security updates. |

# 10. Reviewer Verification \| Internal Working Notes

The following items are reviewer checks, not additional approved SIA conditions. Complete them in the authorized work environment before CCB submission.

- Confirm the actual PHP runtime in SPW and validate KEV remediation with UV/CPOC. The supporting correspondence shows a different PHP branch than the release notes; the evidence does not independently establish coverage of the target runtime.

- Public release records were refreshed on 12/16/2026. Confirm exact source versions, package backports, enabled extensions and deployment configuration; validate remaining CVE severity and applicable remediation dates. The MediaWiki list in Section 5 is a selected, severity-checked set, not a complete applicability determination. Newly released December advisories have not all been individually scored. Recheck KEV status before submission.

- Confirm whether any remaining applicable KEVs affect publicly exposed assets and trigger mandatory remediation or shutdown requirements. Conditional approval does not override these obligations.

- Confirm that the proposed Q2 MediaWiki schedule complies with applicable remediation deadlines; do not treat the proposed schedule as an authorized exception.

- Reconcile the nine overdue Amazon Linux findings with the correspondence referencing ten breached findings. Do not classify retained DNF packages as false positives without validation.

- Verify the reported OpenSSL remediation against a subsequent scan. Retain original counts until validated; the 24 instances discussed in the correspondence are not necessarily the full scan total.

- Confirm the detected Moment.js version, applicable advisory, and corrective action. Do not assign a specific CVE without matching the scanner evidence.

- Retain the verified CR metadata, ATO information, complete scanner tables, standard USDA/FNA requirements, and approved handling markings from the official SIA template. These source sections are not reproduced in full here.


### Supplemental MediaWiki advisory inventory (reviewer working notes)

The vendor announcements below also identify the following CVEs. These are candidates for component-level applicability review, not confirmed SPW findings. Severity not independently verified for these additional entries; consult each CVE record before moving into the severity-ranked SIA list. The full announcements also cover bundled extensions, some of which may not be installed.

- [1.43.12 release announcement](https://lists.wikimedia.org/hyperkitty/list/mediawiki-announce@lists.wikimedia.org/thread/LHSEHQXIZ6RE63D7NIOEREQXB26JJLLE/): [CVE-2026-132671](https://www.cve.org/CVERecord?id=CVE-2026-132671), [CVE-2026-132675](https://www.cve.org/CVERecord?id=CVE-2026-132675), [CVE-2026-132676](https://www.cve.org/CVERecord?id=CVE-2026-132676), [CVE-2026-132677](https://www.cve.org/CVERecord?id=CVE-2026-132677), [CVE-2026-132680](https://www.cve.org/CVERecord?id=CVE-2026-132680), [CVE-2026-132681](https://www.cve.org/CVERecord?id=CVE-2026-132681), [CVE-2026-132682](https://www.cve.org/CVERecord?id=CVE-2026-132682), [CVE-2026-132685](https://www.cve.org/CVERecord?id=CVE-2026-132685), [CVE-2026-132686](https://www.cve.org/CVERecord?id=CVE-2026-132686), [CVE-2026-132687](https://www.cve.org/CVERecord?id=CVE-2026-132687), [CVE-2026-132688](https://www.cve.org/CVERecord?id=CVE-2026-132688), [CVE-2026-132693](https://www.cve.org/CVERecord?id=CVE-2026-132693), [CVE-2026-132694](https://www.cve.org/CVERecord?id=CVE-2026-132694), [CVE-2026-132696](https://www.cve.org/CVERecord?id=CVE-2026-132696), [CVE-2026-132708](https://www.cve.org/CVERecord?id=CVE-2026-132708), [CVE-2026-132709](https://www.cve.org/CVERecord?id=CVE-2026-132709), [CVE-2026-132710](https://www.cve.org/CVERecord?id=CVE-2026-132710), [CVE-2026-132711](https://www.cve.org/CVERecord?id=CVE-2026-132711), [CVE-2026-132713](https://www.cve.org/CVERecord?id=CVE-2026-132713), [CVE-2026-132715](https://www.cve.org/CVERecord?id=CVE-2026-132715), [CVE-2026-132717](https://www.cve.org/CVERecord?id=CVE-2026-132717), [CVE-2026-132718](https://www.cve.org/CVERecord?id=CVE-2026-132718), [CVE-2026-132720](https://www.cve.org/CVERecord?id=CVE-2026-132720), [CVE-2026-132726](https://www.cve.org/CVERecord?id=CVE-2026-132726), [CVE-2026-132728](https://www.cve.org/CVERecord?id=CVE-2026-132728), [CVE-2026-132730](https://www.cve.org/CVERecord?id=CVE-2026-132730), [CVE-2026-132735](https://www.cve.org/CVERecord?id=CVE-2026-132735).
- [1.43.14 release announcement](https://lists.wikimedia.org/hyperkitty/list/mediawiki-l@lists.wikimedia.org/thread/A652ML3CXZPCBHG4WWUS5R3OXLAXK4V2/): [CVE-2026-151261](https://www.cve.org/CVERecord?id=CVE-2026-151261), [CVE-2026-151262](https://www.cve.org/CVERecord?id=CVE-2026-151262), [CVE-2026-151263](https://www.cve.org/CVERecord?id=CVE-2026-151263), [CVE-2026-151265](https://www.cve.org/CVERecord?id=CVE-2026-151265), [CVE-2026-151267](https://www.cve.org/CVERecord?id=CVE-2026-151267), [CVE-2026-151271](https://www.cve.org/CVERecord?id=CVE-2026-151271), [CVE-2026-151275](https://www.cve.org/CVERecord?id=CVE-2026-151275), [CVE-2026-151277](https://www.cve.org/CVERecord?id=CVE-2026-151277), [CVE-2026-151283](https://www.cve.org/CVERecord?id=CVE-2026-151283), [CVE-2026-151284](https://www.cve.org/CVERecord?id=CVE-2026-151284), [CVE-2026-151285](https://www.cve.org/CVERecord?id=CVE-2026-151285), [CVE-2026-151286](https://www.cve.org/CVERecord?id=CVE-2026-151286), [CVE-2026-151287](https://www.cve.org/CVERecord?id=CVE-2026-151287), [CVE-2026-151288](https://www.cve.org/CVERecord?id=CVE-2026-151288), [CVE-2026-151289](https://www.cve.org/CVERecord?id=CVE-2026-151289), [CVE-2026-151290](https://www.cve.org/CVERecord?id=CVE-2026-151290), [CVE-2026-151291](https://www.cve.org/CVERecord?id=CVE-2026-151291), [CVE-2026-151292](https://www.cve.org/CVERecord?id=CVE-2026-151292), [CVE-2026-151323](https://www.cve.org/CVERecord?id=CVE-2026-151323), [CVE-2026-151333](https://www.cve.org/CVERecord?id=CVE-2026-151333), [CVE-2026-151341](https://www.cve.org/CVERecord?id=CVE-2026-151341).

### Suggested remaining application-team clarification

Hi All,

Thank you for providing the release notes and updates. Could you please confirm the current deployed versions of MediaWiki, PHP, and Matomo and whether PHP [8.2.36](https://www.php.net/ChangeLog-8.php#8.2.36) (or an equivalent vendor-patched build) and Matomo [5.14.4](https://matomo.org/changelog/matomo-5-14-4/) can be incorporated into this release? If not, please provide the reason and planned remediation dates. Additionally, could you confirm the planned migration to a supported PHP branch before 12/31/2026, or applicable extended vendor support, and whether the proposed MediaWiki Q2 upgrade can be accelerated for applicable security fixes?

Thank you,
Nathan

## Recommendation rationale

The release provides positive security improvements and the application team has supplied responses to outstanding findings. Conditional approval is a proposed ISD recommendation, subject to the applicable KEV requirements and reviewer validation. If a mandatory restriction applies, reassess the recommendation before CCB submission.

## Handling

Use only within the authorized work environment. Preserve applicable source-document handling restrictions and confirm the required markings before forwarding.
