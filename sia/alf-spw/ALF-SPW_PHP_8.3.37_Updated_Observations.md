# ALF-SPW: PHP Security Observation Update

CR202612040855 | Release 6.5 | Planned deployment: 12/18/2026

## ISD Security Observations

- **Upgrade to PHP [v8.3.37](https://www.php.net/ChangeLog-8.php#8.3.37)**
  - The application team confirmed on 12/16/2026 that PHP v8.3.37 is planned for Release 6.5, replacing the originally proposed [v8.2.35](https://www.php.net/ChangeLog-8.php#8.2.35).
  - PHP v8.3.37 was released on 11/19/2026 and is the latest published patch within the PHP 8.3 branch as of 12/16/2026.
  - PHP 8.3 remains under [upstream security support](https://www.php.net/supported-versions.php) through 12/31/2027.
  - This version includes the security fixes introduced in [v8.3.36](https://www.php.net/ChangeLog-8.php#8.3.36), addressing the following two Critical vulnerabilities listed in the [CISA KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog):
    - Critical (9.2): [CVE-2026-109618](https://nvd.nist.gov/vuln/detail/CVE-2026-109618): Remote code execution through memory corruption.
    - Critical (9.2): [CVE-2026-109619](https://nvd.nist.gov/vuln/detail/CVE-2026-109619): Remote code execution through stale request state.
    - The application team previously reported that these vulnerabilities were addressed.
  - Version [8.3.37](https://www.php.net/ChangeLog-8.php#8.3.37) includes the following additional security fixes. No additional CISA KEVs were identified among these CVEs in the prior review on 12/16/2026:
    - Critical (9.2): [CVE-2026-129289](https://www.tenable.com/cve/CVE-2026-129289): PHP-FPM request smuggling and potential remote code execution.
    - Critical (9.2): [CVE-2026-129496](https://www.tenable.com/cve/CVE-2026-129496): Timezone cache memory corruption.
    - Critical (9.2): [CVE-2026-126714](https://www.tenable.com/cve/CVE-2026-126714): Session corruption and potential remote code execution.
    - Critical (9.2): [CVE-2026-115560](https://www.tenable.com/cve/CVE-2026-115560): Session serialization mismatch and potential remote code execution.
    - Critical (9.2): [CVE-2026-129481](https://www.tenable.com/cve/CVE-2026-129481): Session shutdown use-after-free.
    - High (8.8): [CVE-2026-129291](https://www.tenable.com/cve/CVE-2026-129291): Local privilege escalation.
    - High (8.7): [CVE-2026-127960](https://www.tenable.com/cve/CVE-2026-127960): Denial of service.
    - High (8.2): [CVE-2026-128064](https://www.tenable.com/cve/CVE-2026-128064): Plaintext data exposure.
    - High (7.7): [CVE-2026-128090](https://www.tenable.com/cve/CVE-2026-128090): PHAR signature verification bypass.
    - Medium (6.9): [CVE-2026-129538](https://www.tenable.com/cve/CVE-2026-129538): CGI out-of-bounds memory access.
    - Medium (6.3): [CVE-2026-129506](https://www.tenable.com/cve/CVE-2026-129506): SOAP use-after-free.
    - Medium (6.3): [CVE-2026-15353](https://www.tenable.com/cve/CVE-2026-15353): SOAP information disclosure.
    - Medium (5.3): [CVE-2026-129292](https://www.tenable.com/cve/CVE-2026-129292): PHP-FPM cross-site scripting.
  - PHP has [announced an upcoming security release](https://www.php.net/) scheduled for 12/17/2026, with fixes rated up to Critical severity. ISD recommends reviewing the upcoming security fixes and incorporating applicable updates within permitted remediation timeframes.

## Detailed ISD Recommendation: Additional Condition

- The application team must review the PHP security updates scheduled for 12/17/2026 and remediate applicable vulnerabilities within permitted remediation timeframes.

## Reviewer Notes (not for insertion into the SIA)

- Retain the Conditional Approval recommendation and existing conditions, including VPMWG coordination.
- Replace the original PHP 8.2.35 observation in its entirety. Update any other references to the planned PHP version in the SIA.
- The application team's confirmation is a deployment plan, not evidence of completed remediation.
- The listed CVEs, scores, dates and KEV assessment are carried forward from the preceding review; they were not independently revalidated during creation of this Markdown file. Verify applicability to the deployed build and any vendor-specific backports, and reassess the 12/17/2026 security release when published.
