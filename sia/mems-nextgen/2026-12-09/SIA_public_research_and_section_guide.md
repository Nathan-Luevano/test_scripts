# SIA public research and section guide

Review reference dated 2026-12-09. This document contains public vendor research and generic SIA drafting guidance, not a completed or approved agency assessment. No internal scan counts, asset identifiers, correspondence, implementation status, CR numbers or actual risk decisions are included. Populate the formal SIA using authorized evidence in the approved environment.

## CR Information

Record CR identifier, proposed change summary (2-4 words), change type, request date, planned deployment date, categorization, HVA designation, ISD POC, FISMA ATO boundary and ATO expiry. Verify current values against the CR and authorization record.

## Description of Proposed Changes

Summarize environment, release scope, maintenance work and security fixes. Distinguish target versions from intermediate tickets and actual deployed versions. Resolve contradictory planned/completed language in release notes. Attach evidence only in approved systems.

## ISD Recommendation

Choose Approve, Conditionally Approve or Defer following applicable policy and reviewer concurrence. Do not infer approval solely from a positive change or absence of public exposure.

## ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

Suggested wording: "ISD has identified positive security impacts from this change request through software upgrades intended to address existing vulnerabilities. There are outstanding vulnerabilities identified by the following vulnerability scanning tools: [verified tools]." Use only where supported. State material adverse or potential security impacts and coverage limitations separately.

## ISD Security Observations

Identify affected and proposed versions, release dates, support status, relevant CVEs, vendor-fixed versions and residual risk. Keep concise, and distinguish public advisory applicability from observed deployment facts.

### Apache Tomcat (public research)

- Apache lists 10.1.62 under November 16, 2026 security fixes and still labels 10.1.63 as not yet released on December 9. Do not prescribe an unavailable build as an unconditional deployment requirement.
- 10.1.62 resolves issues including CVE-2026-116830 (HTTP/2 DoS) and CVE-2026-118028 (request processing after redirect). CVE-2026-133325, rated Critical by Apache, affects TLS 1.3/TLS-PSK clustering in 10.1.62; Apache recommends TLS 1.2 pending the fixed release. Validate whether the feature is used. CVE-2026-95517 concerns deprecated EncryptInterceptor and requires configuration migration rather than assuming version-only closure.
- Sources: [Apache advisories](https://tomcat.apache.org/security-10.html), [release catalog](https://release-catalog.apache.org/tomcat/index.html), [Tenable plugin](https://www.tenable.com/plugins/nessus/383822).

### Elasticsearch and Elastic Stack

- ESA-2026-227 (vendor High 7.4) and ESA-2026-201 (vendor High 7.5) list fixed Elasticsearch versions 8.19.24, 9.4.9 and 9.5.6. Version 9.5.7 contains additional fixes, including CVE-2026-133891 (field-level authorization) and CVE-2026-114938 (Java4Shell, relevant bundled-JDK/platform configurations).
- Elastic lists Elasticsearch 9.6.0 released December 7, 2026. Prefer the current supported security-fixed patch on the appropriate tested branch; newer minor releases are not inherently required. Verify Elasticsearch, Logstash and Kibana versions separately, plus JVM and deployment type.
- Sources: [ESA-2026-227](https://discuss.elastic.co/t/elasticsearch-8-19-24-9-4-9-9-5-6-security-update-esa-2026-227/391364), [ESA-2026-201](https://discuss.elastic.co/t/elasticsearch-8-19-24-9-4-9-9-5-6-security-update-esa-2026-201/391356), [ESA-2026-j72g-whpg](https://discuss.elastic.co/t/elasticsearch-9-5-7-security-update-esa-2026-j72g-whpg/391844), [Java4Shell advisory](https://discuss.elastic.co/t/elasticsearch-logstash-8-19-26-9-4-10-9-5-7-and-elastic-cloud-enterprise-3-8-7-4-2-2-java4shell-cve-2026-114938-security-update-esa-2026-vpcg-q2wh/391703), [release history](https://www.elastic.co/downloads/past-releases?product=elasticsearch).

### Spring Boot and Spring Security

- Spring Boot 4.0.10 and 4.1.3 were published November 20, 2026; 4.2.0 was published November 19. Boot 4 requires Java 17 or newer and servlet deployments require Servlet 6.1+ (supported embedded Tomcat 11.0.x). Tomcat 10.1 is not the supported servlet container for Boot 4. Confirm embedded vs external container and component boundaries.
- Spring Security advisories of November 19 include CVE-2026-59330 (High, WebAuthn counter validation), CVE-2026-59333 (High, IP address matching, 7.1 only), CVE-2026-59331 (High, RSocket DoS), CVE-2026-59273 (Medium, conditional RCE), CVE-2026-59329 (Low, username enumeration), and CVE-2026-59400 (Medium, OAuth2 client secret disclosure).
- Applicable fixes are available in OSS 7.0.9 and 7.1.3; 7.0.8.1 and 7.1.2.1 are enterprise-only. Check the resolved dependency tree/BOM and feature preconditions; Spring Boot, Spring Framework and Spring Security are distinct projects.
- Sources: [Boot requirements](https://docs.spring.io/spring-boot/4.0/system-requirements.html), [Boot dependency management](https://docs.spring.io/spring-boot/4.0/appendix/dependency-versions/index.html), [Boot 4.0.10](https://spring.io/blog/2026/11/20/spring-boot-4-0-10-available-now/), [Boot 4.1.3](https://spring.io/blog/2026/11/20/spring-boot-4-1-3-available-now/), [Boot 4.2.0](https://spring.io/blog/2026/11/19/spring-boot-4-2-0-available-now/), [security advisories](https://spring.io/security/), [fixed versions and enterprise distinctions](https://spring.io/security/cve-2026-59273/).

### Node.js

- October 21 releases addressed CVE-2026-111497 (Brotli decoder memory corruption/RCE): 22.23.4, 24.22.1 and 26.12.1.
- November 11 security releases included 22.23.5, 24.22.3 and 26.13.1.
- December 9 official advisory links 22.24.0, 24.24.0 and 26.15.0, addressing further vulnerabilities including TLS validation and permission-model issues. Use current supported patched versions in the tested release line; distinguish build-only and runtime installations and confirm ownership.
- Sources: [October release](https://nodejs.org/en/blog/vulnerability/october-2026-security-releases), [November release](https://nodejs.org/en/blog/vulnerability/november-2026-security-releases/), [December release](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases).

### OpenSSL, Tanium, operating system and database

- OpenSSL 3.5.10 is a December 1, 2026 security patch; the 3.5 LTS line is supported through April 8, 2030. OpenSSL 1.0.2 is a legacy extended-support line. Check actual file path and package ownership, including distribution backports.
- TAN-2026-116 (CVE-2026-108323, Medium) has vendor fixes 7.7.3.8351, 7.8.2.1263 and 7.8.4.1399 or newer in their respective branches. Do not conflate the separate client DoS issue with embedded OpenSSL findings. Upgrade a vendor-managed product via its supported package and approval path, not independent replacement of embedded libraries.
- Verify exact Windows KB supersedence and installed OS build using MSRC, and exact database source/target versions using vendor release/security notes. Avoid claiming specific CVE remediation when the target version is unspecified.
- Sources: [OpenSSL notes](https://www.openssl-library.org/news/openssl-3.5-notes/), [OpenSSL releases](https://www.openssl-library.org/source/), [Tanium bulletin](https://security.tanium.com/TAN-2026-116/), [Microsoft MSRC](https://msrc.microsoft.com/update-guide), [Oracle CPU](https://www.oracle.com/security-alerts/).

## Security Tool Vulnerability Summaries

### Tenable Nessus

Use template wording identifying tool purpose, scan date, total and severity distribution. Group by applicable remediation status, responsible party and severity. Include counts, dates, precise plugin names and CVE/KEV data. Reconcile owner assignments using authoritative evidence, preserve counts, and avoid counting multiple plugin detections as distinct hosts/CVEs. Consolidate repeated communications above the lists. Differentiate planned fixes from verified closure.

### Invicti

Record scan date, scoped environment and findings. For expiring certificates, verify actual expiration and renewal before treating the finding as routine; generic SLA may be later than expiry.

### SonarQube

Verify current scan date, repository/branch, vulnerabilities and hotspots. Do not copy old zero counts. Hotspots are review items, not necessarily confirmed vulnerabilities.

### Wiz and other applicable tools

Review scoped Wiz results and reconcile with other sources and central remediation tracking. Do not double count duplicate observations; document coverage gaps. Add Defender or other tool summaries only when applicable.

## Detailed ISD Recommendation with Conditions

Use concise measurable conditions, tailored to evidence and reviewer direction:

- Confirm final supported, security-fixed software and dependency versions and document applicable interim mitigations or non-applicability.
- Coordinate with the responsible platform or application team to provide remediation status and specific dates for outstanding findings.
- Prioritize overdue findings and meet all applicable departmental and CISA deadlines. Escalate unmet mandatory deadlines rather than using conditional approval as an extension.
- Verify release-related fixes through subsequent scans or other accepted evidence.

## Separate USDA/FNA Requirements

Retain the currently approved template for outage notification, platform compliance, personnel suitability and remote access. Verify leadership notification list; do not copy stale names.

## Risk Management Summary

Answer project lead awareness, scanning/baseline compliance, known vulnerabilities, privacy/PII and records management from current evidence. A successful scan alone is not proof of compliance. Distinguish no identified concern from no risk.

## Impacted NIST SP 800-53 Controls

RA-5 (Vulnerability Monitoring and Scanning) is commonly relevant. Consider SI-2, AC-12, CM-3 and other controls only if their implementation is affected and reviewer concurrence supports inclusion. Status should reflect the applicable approved remediation timeframes, not obsolete blanket severity SLAs.

## Analyst appendix: BOD 26-04 and script requirements

CISA BOD 26-04 (June 10, 2026) uses four decision inputs: KEV membership, public exposure, automatability and technical impact. Outcomes include 3 days plus forensic investigation, 3 days, 14 days, 60 days and fix on system upgrade. An internal KEV can still have a 3-day plus forensic investigation deadline when both automatability and total technical impact apply; other internal KEV combinations map to 14 days. Do not confuse a local initiative deadline with the underlying directive.

The directive text, reviewed via an accessible mirror, describes the clock as beginning on KEV listing or agency identification with CDM dashboard update, whichever occurs first. Validate agency transition/implementation rules and actual timestamps. The old first-seen plus severity algorithm is not sufficient to calculate these risk-based deadlines. Unknown inputs must be routed to manual review. Use CVE/asset-level determinations, reconcile multiple CVEs per plugin, and preserve independent scan occurrence counts and deadline provenance.

Sources: [CISA announcement](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/41b445a), [directive](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk), [SSVC decision table](https://certcc.github.io/SSVC/howto/cisa_response/), [KEV catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog), [NIST 800-53](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final).

## Final reviewer checks

Verify current evidence, scope, owner and policy; confirm exact deployed versions; reconcile scan counts and source dates; check current Wiz/SAST coverage; verify mandatory deadlines and waiver scope; ensure conditions are specific and do not substitute for required remediation. Store completed assessments and internal evidence in authorized locations.

Folder convention: sia/<application>/<YYYY-MM-DD>/ (review date). Preserve historical links; use separate subfolders for multiple reviews on the same date where needed.
