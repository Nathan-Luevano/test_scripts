# SIA Security Observations: Version, CVE, and Lifecycle Standard

**Purpose:** Reusable, concise guidance for ISD Security Impact Analyses (SIAs) involving upgrades, patch releases, framework migrations, or vulnerable software. Use the full version-to-version CVE analysis when a software version actually changes. When existing software is identified as out of support, or a team explains deferred remediation by citing lifecycle upgrades, use the separate support analysis below even if no software upgrade is in scope for the CR. Infrastructure retirement/decommissioning SIAs use change-specific observations. See the [SIA review and drafting playbook](SIA_review_and_drafting_playbook.md) for scope, wording, vulnerability evidence, lifecycle follow-up, and infrastructure guidance.

## Required research and evidence, per component

1. **Version path.** Establish the *currently deployed* version, the *exact version targeted by the change request*, and the *latest generally available, production-appropriate, vendor-supported version* as of the SIA review date. Also capture the latest patched release within the selected major/minor support line when different from the absolute latest major release. Do not confuse a release candidate, nightly, EOL branch, or prerelease with a production recommendation.
2. **Official version hyperlink and release notes.** Make the currently deployed version, proposed version, latest patched same-line version, and latest supported version clickable to their respective official version-specific vendor release/changelog/advisory pages. Include a separate release-notes link for **every version discussed**. Where no direct vendor version permalink exists, use the official version index with an explicit label. Do not invent a URL or assert exact versions/dates without verification.
3. **Fixed by the proposed upgrade.** Identify every material, verified CVE addressed between the deployed and proposed versions that affects this deployment, as confirmed by official advisories/patch histories and relevant applicability. Link each CVE to a primary vendor advisory (or NVD/CISA as appropriate), include **severity** and whether it is a CISA **KEV**. Sort **Critical > High > Medium > Low** within the section. Avoid dumping unrelated CVEs that do not affect the product/configuration or platform.
4. **Outstanding in the proposed target.** Independently research known CVEs affecting the **proposed target version** as of the review date (including vulnerabilities fixed by later patches), verify actual applicability and fixed-version ranges, and present them with their own links and severity, sorted Critical to Low. Clearly distinguish confirmed exposure, conditional applicability, and insufficient evidence; never call something fixed based only on the version being more recent.
5. **Additional CVEs fixed by upgrading further.** If the proposed target is not the latest safe supported release, identify the exact later release(s) fixing each remaining relevant CVE. Name the **minimum confirmed fixed release** and separately the **latest supported release**, link both versions and both release notes. A latest release is not automatically the minimum necessary fix, and a latest major upgrade may involve breaking changes.
6. **Support / EOL.** Record the vendor-confirmed support status and EOL/end-of-security-support date for both the proposed and recommended versions. EOL generally applies to a **major/minor support line**, not individual patch builds: explicitly say so when both versions share the same lifecycle. Differentiate end of general maintenance, end of security support, and final EOL if the vendor distinguishes them. Link the official lifecycle page.
7. **Team communication.** When the proposed release omits known applicable fixes, ask a single targeted, non-duplicative question: why that version, whether the patched same-branch release can be adopted, and whether a compatibility, testing, vendor, freeze, or rollout constraint exists. Record the team's response faithfully with date, attribution, and any specific timeline, not assumptions. Ask only what supplied release notes and correspondence do not already answer.
8. **Decision relevance.** Clearly distinguish **new risks introduced by the CR**, **existing inherited platform findings**, and **mitigations accomplished by this release**. Escalate Critical/High, confirmed KEVs, overdue remediation, and exposure to public-facing assets under verified applicable departmental guidance. Consult responsible platform owners when findings belong to vendor-controlled or managed packages; do not recommend independent COTS dependency updates.

## Existing software lifecycle analysis (reviewer feedback, December 22, 2026)

When existing software and planned upgrades are mentioned in connection with a vulnerability or deferred remediation, record the owner's reported **current** version, vendor/distribution, target version if known, scheduled release or timeframe, tracking status and reason for deferment. Distinguish future upgrade activities from the change under review.

- Independently verify support status for each current support line using official vendor links. Distinguish active or maintenance security support, end of open-source support, extended/commercial coverage, last planned update and EOL. Do not assume the same support dates for all Java distributions or package sources.
- Compare the supported-through date with the planned upgrade date and explicitly identify a gap or unsupported period when applicable. If a team only provides a year, retain that precision.
- In the relevant vulnerability note, separate **Application team statement** from **ISD Comments**. Use brief bullets such as "[Product branch] | No longer supported. [Linked lifecycle milestone] ended [date]." or "[Product branch] | Still supported. [Linked support end date]; planned upgrade [date/timeframe]."
- If healthy and scoped enterprise scans did not identify vulnerabilities for that product, state the scoped scan observation with a date. Unsupported status still warrants assessment even if no scanner findings were identified, and still-supported status does not establish that all security patches are installed.
- Where the actual distribution or support coverage is uncertain, explicitly qualify the lifecycle determination and confirm when decision-relevant.
- Identify confirmed out-of-support software for the applicable VPMWG replacement-progress follow-up condition. List only the applicable EOL components and dates. Supported software may require separate vulnerability or schedule action where justified.
- Apply the detailed current-to-proposed CVE comparison above to actual version changes. For a future upgrade not in the CR, avoid implying remediation or requiring an exact future patch target unless a particular risk or reviewer question makes it necessary.

See the [playbook's lifecycle section](SIA_review_and_drafting_playbook.md#3-software-support-and-lifecycle-analysis) for example wording and verified public reference sources.

## Standard output format (copy and paste)

**ISD Security Observations:**

- **[Component / framework]: [proposed exact version]**
  - **Upgrade:** [currently deployed version](OFFICIAL_VERSION_URL) → [proposed version](OFFICIAL_VERSION_URL). Release notes: [current](OFFICIAL_RELEASE_NOTES_URL) | [proposed](OFFICIAL_RELEASE_NOTES_URL).
  - **CVEs remediated by proposed upgrade** (applicable to deployed configuration; ordered by severity):
    - **Critical:** [CVE-YYYY-NNNNN](OFFICIAL_ADVISORY_URL), brief vulnerability description; fixed in [exact version](OFFICIAL_VERSION_URL).
    - **High:** [CVE-YYYY-NNNNN](OFFICIAL_ADVISORY_URL), brief description; fixed in [exact version](OFFICIAL_VERSION_URL).
    - **Medium/Low:** Include only meaningful, confirmed findings, with individual severity and references.
    - If none verified, state: **No applicable CVE remediation independently confirmed from the supplied upgrade path.**
  - **CVEs potentially remaining in proposed version** (ordered by severity):
    - **Critical:** [CVE-YYYY-NNNNN](OFFICIAL_ADVISORY_URL), brief description; affected versions [range]; corrected in [minimum fixed release](OFFICIAL_VERSION_URL). **KEV: yes/no, checked as of date**. State if configuration/exposure confirmation is pending.
    - **High:** [CVE-YYYY-NNNNN](OFFICIAL_ADVISORY_URL), brief description; fixed in [minimum fixed release](OFFICIAL_VERSION_URL).
    - If none verified, state: **No applicable outstanding CVEs identified in the sources reviewed as of [date]; this is not proof that the release has no vulnerabilities.**
  - **Recommended version:** [latest patched same-support-line version](OFFICIAL_VERSION_URL), [release notes](OFFICIAL_RELEASE_NOTES_URL). **Latest production-supported release:** [version](OFFICIAL_VERSION_URL), [release notes](OFFICIAL_RELEASE_NOTES_URL). Identify if the two are the same; note migration/compatibility risk for a different major version.
  - **Additional fixes from further upgrade:** [severity] [CVE link], fixed in [exact version link], and relevant release/advisory link; repeat only for applicable, confirmed findings (ordered Critical, High, Medium, Low).
  - **Support lifecycle:** Proposed version belongs to [branch] ([vendor lifecycle](OFFICIAL_EOL_URL)), security support ends [exact date or vendor's 'not published']. Recommended version belongs to [branch], security support ends [date]. Same-line patch upgrades ordinarily share branch EOL.
  - **Application team statement:** On [date], the team stated: “[actual response or accurate paraphrase].” If unconfirmed, write **Pending confirmation**, not an invented quotation.
  - **ISD observation/recommendation:** One or two factual sentences linking the version delta to residual security risk. Identify responsible team, precise action and target timing *only when supported*. Put binding requirements in the SIA Conditions section, not in an ambiguous advisory bullet.

Omit template bullets for severity levels or upgrades with no applicable evidence. Never create placeholder CVE IDs or fictional official URLs in final SIA copy. Prefer a brief grouping by component with a small number of relevant linked CVEs. Keep detailed scanning-tool instance totals and inventories in **Security Tool Vulnerability Summaries**, not repeated here unless needed to explain a major risk.

## Validation checklist

- [ ] Component and exact proposed patch version are established; environment scope is clear.
- [ ] Every version cited has an official hyperlink, and every version discussed has linked release notes.
- [ ] Proposed release fixes are separated from CVEs that still affect that release.
- [ ] All cited CVEs are hyperlinked, rated by severity, severity-sorted, applicability-checked, and identified as KEV or not as of the review date.
- [ ] Minimum fixed release, latest patched supported same-line release, and latest suitable supported release are distinguished.
- [ ] Exact vendor branch lifecycle/security EOL dates are given with official links (or marked unverified/unpublished).
- [ ] Version comparisons use the *same component* and accurately account for vendored/backported dependency fixes and supported build variants.
- [ ] The application team's actual reason for an older target version is recorded, or one precise question remains open.
- [ ] Resolved fixes are not claimed until release scope/deployment/verification supports closure.
- [ ] Findings already documented in the scanning summaries are not incorrectly attributed to the software change.
- [ ] Scope and wording comply with current departmental KEV and remediation guidance; consult reviewer as required.

## Reviewer guidance

A short observation is better than a speculative exhaustive advisory dump. Include only verified, materially relevant vulnerabilities; separate **known exposure**, **conditional exposure**, and **not enough information**. Prefer vendor release notes/security advisories and the CISA KEV catalog, then NVD for CVE metadata. Re-check the advisory, KEV inclusion and vendor lifecycle immediately before finalizing a dated SIA. Use the date **as of [review date]**, since newest builds, CVE applicability and support status change.
