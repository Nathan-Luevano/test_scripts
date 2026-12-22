# SIA review and drafting playbook

**Maintained:** December 22, 2026.  
**Audience:** Analysts preparing Security Impact Analyses (SIAs) and reviewer briefings.  
**Status:** Working review guidance synthesized from recent reviewer discussions and prior review drafts. The approved SIA template, current governing requirements, and the reviewer remain authoritative.

This is a general-purpose reference. Populate actual assessment facts only in authorized work systems. Keep marked material, customer identifiers, scanner exports, internal correspondence, exact network configurations, and completed internal SIAs in their authorized locations. Examples below are generic or public vendor facts. They do not describe a particular deployment.

## Start here

1. Read the current CR, release notes, relevant architecture or change forms, and previous review for context. Identify exactly what will change and when. Use the most recent evidence for this CR.
2. Determine the change type and scope. Separate security effects of the change, existing conditions relevant to the decision, and unrelated findings. Identify responsible application, platform, security, and service owners when relevant.
3. Review the applicable enterprise security tools against the actual asset, repository, environment, and time period. Establish scan coverage, not just finding counts.
4. Research applicable software versions, security fixes, known exploited vulnerabilities (KEVs), and support lifecycles. Investigate material inherited issues encountered during review even if the current release does not change that component.
5. Resolve the smallest set of questions that could affect the recommendation, conditions, factual accuracy, or executive understanding. Use existing evidence and internal specialists before repeating a question to an application team.
6. Draft concise findings, support analysis, and conditions, clearly separating verified facts, owner statements, plans, and outstanding evidence.
7. Reread as the decision-maker. Would a reader understand the change, risk, what has already happened, what remains, why timing matters, and what action is required?

## 1. Structure of the SIA

Use the current approved template and retain its required fields, markings, links, and standing requirements. Keep working assumptions and analyst-only questions out of final copy.

| Section | What belongs there |
|---|---|
| Proposed Change Summary | Short established release identifier, e.g. "Application Release 12", or concise action and object, e.g. "Firewall Decommissioning". Verify the official designation. |
| Description of Proposed Changes | What the release or infrastructure change actually does, affected services/environments, and key security-sensitive functions. Use the CR/release notes. |
| ISD Recommendation | Approve, Conditional Approval, or other recommendation supported by applicable requirements and reviewer concurrence. State the recommendation plainly. |
| ISD Analysis | Net security effect of the change, material residual risk, and significant scanner or coverage concerns relevant to the decision. |
| ISD Security Observations | Concise analysis of actual proposed changes (including version upgrades, authentication, authorization, network, logging, data, or resource disposition). If no additional impact is identified, say so narrowly. |
| Security Tool Vulnerability Summaries | Actual scan results, scope, dates, instance counts, severity, remediation timeframes, KEVs, responsibility, owner responses, and analyst comments or lifecycle analysis relevant to those findings. |
| Detailed ISD Recommendation | Specific actionable conditions, with owner, action, object, and required timing or deliverable where supported. Separate standing organizational obligations. |
| Risk Management Summary / controls | Evidence-backed answers, relevant NIST control IDs, residual risk, privacy/retention, and authorization information. |

### Writing standard

- Use direct sentences, meaningful subject headings, compact bullets, and nested bullets for grouped evidence. Multiple sentences in one bullet are fine when they explain the same point.
- Use consistent terminology and capitalization for product names, environments, application names, CRs, dates, severity, and organizational groups.
- Write the fact, why it matters, and what is needed (if applicable). Avoid generic lists of hypothetical risks when the change is straightforward.
- Record attribution precisely: "The application team stated...", "The platform team confirmed...", "The [date] scan identified...", "ISD reviewed...". A statement relayed by another team should identify its original source.
- Always identify whether a version is **currently deployed**, **proposed for this CR**, **planned for a future release**, or **recommended**. Where deployment is unverified, say "reported currently in use".
- Avoid ambiguities such as "fixed", "updated", "will address", "all", "approved", "no vulnerabilities", or "end of life" without the relevant scope, evidence, and status.
- Use links anchored on the actual version, official release notes, CVE ID, support policy, and applicable authoritative references. Keep scan dashboard links within authorized systems.
- Use dates with a year. Report the source's actual level of precision (e.g. month or calendar year), and do not turn tentative schedules into commitments.
- Do not repeat detailed scanner findings in Security Observations. Refer to them in ISD Analysis only when they materially affect the decision.
- Separate team explanation from analyst conclusion with a short **ISD Comments** subsection when the explanation introduces a new risk or question, such as deferred remediation due to software lifecycle work.

## 2. Releases and software changes

### A. Scope first

- Compare the CR and release notes. A product mentioned in an email may be a future maintenance activity or an inherited dependency. A release that only changes display labels, terminology, wording, or documentation may warrant no additional security observation.
- Check whether the seemingly administrative change actually alters underlying identifiers, permissions, account assignments, routing, workflow rules, endpoints, integrations, notifications, or record visibility. Where there is a credible change, verify continued authorized access and correct behavior. Ask for targeted validation rather than inventing a security control.
- For functional changes, review authentication and session behavior, roles, privilege boundaries, access separation, file upload/download handling, API input validation, credentials, data sensitivity, audit events, and external communication only as relevant. Check whether the release weakens or removes an existing control.
- For new components or migrations, evaluate authorization boundary, data flows, integration identity and privileges, network exposure, logging, scan onboarding, baseline/configuration, and rollback. If deployment or recommit after a migration falls outside the current approved CR, flag the need for the appropriate subsequent change request based on the reviewer and change process.

### B. When a software upgrade is actually in scope

For each component, independently verify the following (use the [version/CVE standard](SIA_security_observations_version_CVE_standard.md) for detailed formatting).

| Evidence | Analyst question |
|---|---|
| Deployed version and vendor/distribution | What exact major/minor/patch/build is actually running, and where? Are there bundled or backported packages? |
| Proposed exact version | What target is included in this CR, and what do official release notes establish? |
| Security fixes | Which relevant vulnerabilities/security fixes are introduced between the deployed and proposed versions? Link each verified material CVE, severity/CVSS when available, fixed version, and KEV status. |
| Remaining vulnerabilities | Which applicable CVEs remain in the proposed version? Which later minimum fixed version resolves them? |
| Latest supported release | Is the target the latest patched supported release on the intended line? Is a newer supported major line available? Consider compatibility, LTS, platform/vendor constraints, and maintenance windows. |
| Lifecycle | Is the deployed/target/recommended branch supported, under maintenance, commercially supported, or out of support? When does security support end? |
| Rationale | If a materially safer supported version exists, why is the older target selected? Can the team adopt a patched version without disrupting the release? |

List CVEs from Critical to High, Medium, and Low. Attribute severity to the advisory or CVSS source, specify CVE applicability and exploit status, and check for rejected/withdrawn entries. Include a CVE-less security fix when vendor documentation supports it. If no associated CVE remediation is identified, state that fact with the source scope. Avoid treating a newer version as definitive proof of a fix. Keep broad research in working notes and the essential findings in the SIA.

**Generic observation pattern**

- **[Component]**. The application will upgrade from currently deployed [linked version] to [linked target version] ([linked release notes]). The upgrade addresses [linked CVE] ([severity], KEV [status checked as of date]). [Relevant residual CVE or no applicable outstanding CVEs identified in reviewed advisories]. The latest suitable supported release is [linked version]; [specific justification or pending question]. [Lifecycle and decision-relevant implication].

Omit elements that do not apply; use nested bullets for multiple CVEs. Do not credit a future release with current CR mitigation.

## 3. Software support and lifecycle analysis

This is the additional reviewer lesson from the December 22 discussion. Whenever a team cites "end-of-life software upgrades", "obsolete software", or other upgrade priorities to explain deferred remediation, independently establish **which items really are out of support** and whether timing is reasonable. Include relevant inherited lifecycle risks as ISD Comments even if no software is being upgraded by this CR.

### Required distinctions

- Use the precise current version/support line and vendor, runtime distribution, operating system packaging, edition, or support entitlement (especially Java distributions and commercially supported open-source software). Do not assume that all Java 21 builds share a single vendor lifetime.
- Verify the official support policy and dates. Distinguish active support, maintenance/security-only support, end of open-source support, commercial/extended support, last scheduled patch, and final EOL. If commercial support would change the conclusion, verify that the deployment is covered.
- Compare support status **as of review**, the date support ends, and the team's tentative production upgrade date. If the planned upgrade is beyond support, explain the unsupported interval and what must be tracked. If dates are unknown, state what is missing.
- Validate scoped vulnerability results separately. Unsupported software can warrant action even when enterprise scans identify no findings. Supported software can still have applicable vulnerabilities; lifecycle status is independent of patch currency.
- State what is known about support and vulnerabilities using separate sentences. If scans are healthy and applicable and no findings were identified for that component, use "No [component] vulnerabilities were identified by the applicable enterprise scans as of [date]." If coverage is not established, qualify the statement. Do not use a zero-finding assertion to dismiss a vendor advisory or KEV.
- For **confirmed out-of-support software still in use**, use a focused migration/status condition through the applicable Vulnerability Patch Management Working Group (VPMWG) process where appropriate. Identify the specific unsupported branch and support date. Record owner, planned migration, milestones and periodic status updates. Confirm whether extended support or a waiver changes the disposition.
- For **still-supported software**, state the support end date and compare it against the upgrade plan. Do not automatically add it to the EOL replacement condition. Independently escalate known vulnerabilities, KEVs, missed applicable deadlines, or a planned support gap on their own merits.
- Where the distribution or support entitlement is not confirmed, label the expectation as provisional and verify with the platform owner when material. Do not treat assumed support as established.

### Public lifecycle examples (checked December 22, 2026)

These examples illustrate reading vendor publications; they are independent of any internal asset record. Recheck official sources at every SIA review.

| Product support line | Vendor evidence | Correct analysis as of review date |
|---|---|---|
| Angular 20.x | [Angular v21 documentation / historical release schedule](https://v21.angular.dev/reference/releases) and [current Angular release policy](https://angular.dev/reference/releases) | LTS ended November 28, 2026. Unsupported by the upstream project. |
| Spring Boot 3.5.x | [Spring Boot 3.5.16 release announcement](https://spring.io/blog/2026/06/25/spring-boot-3-5-16-available-now/) | Final OSS release June 25, 2026. Commercial support is available, so confirm coverage before asserting all support has ended. |
| Node.js 22.x | [Node.js release registry](https://nodejs.org/en/about/previous-releases) and [official Release WG schedule](https://github.com/nodejs/Release/blob/main/schedule.json) | Maintenance/LTS support through April 30, 2027. Assess patch level and schedule separately. |
| Amazon Corretto 21 | [Amazon Corretto FAQs](https://aws.amazon.com/corretto/faqs/) | Last planned update July 2030, EOL October 2030. Applies only if Corretto 21 is the actual installed distribution. |

Illustrative timing example: if a maintenance-supported branch ends support April 30 and a migration is planned for March 18 of the same year, the plan precedes EOL by 43 days; confirm that the dates remain achievable. If an upgrade is planned only for a calendar year, avoid claiming there is a specific completion date.

### Copy-ready structure for a deferred-remediation note

- **Application team statement**. The team reported [reason for the finding], and remediation is tracked under [ticket]. The team indicated that remediation is deferred while [specific priority work] is addressed.
  - **[Product A]**. Currently running [version]. Upgrade [confirmed or tentative milestone/date], tracked under [ticket if provided].
  - **[Product B]**. Currently running [version]. Upgrade planned for [timeframe]. Target version [if confirmed].
- **ISD Comments**
  - **[Product A branch] | No longer supported**. Reached [linked support milestone] on [date]. [Scoped scan status if verified]. [Upgrade timing/unsupported interval if relevant].
  - **[Product B branch] | Still supported**. [Linked vendor support milestone] on [date]. The planned upgrade [precedes/follows deadline or timing cannot be assessed].
  - **[Runtime distribution uncertain] | Support status pending verification**. If [vendor/distribution] is in use, [linked lifecycle]; confirm distribution and applicability.

### Generic VPMWG condition

> The application team must provide periodic updates to the Vulnerability Patch Management Working Group (VPMWG) regarding progress to replace the following end-of-support software confirmed to be in use during review of this CR, including planned migration milestones and completion status.
>
> - [Product and branch] ([linked end-of-support date]).
> - [Other confirmed EOL product/branch, if applicable].

Use the current approved meeting cadence, contact channel and condition wording from the organizational template. In the actual SIA, specify only the affected software and appropriate owner. Remove irrelevant supported components. Do not use tracking as risk acceptance or a substitute for a required patch/KEV response.

## 4. Vulnerability review and evidence

### Before summarizing any tool

Confirm environment, scoped identifiers, scan target/project/resource, scan date, scan success/coverage, authentication if relevant, and whether the results are current enough for the conclusion. Reconcile historical and current scopes; a change in totals by itself does not demonstrate remediation. Use "no findings returned", "no applicable target", "coverage not verified", "scan pending" or "findings identified" accurately.

| Tool | Review focus |
|---|---|
| Tenable Nessus | Asset-level instance counts, first/last observed, latest successful scan date, Critical/High and KEVs, applicable remediation thresholds, plugin/CVE/advisory, operating system/vendor ownership, patch/supersedence and rescan evidence. |
| Invicti | Correct DAST URL/environment and deployment scope, relevant categories/severity, scan date, reported vs validated false positives, vendor-controlled functionality, access to reports and accountable owner. |
| SonarQube | Correct repo/branch or scan project, separate vulnerabilities from security hotspots, severity/prioritization, ages and counts, modified-code applicability, security review status and false-positive determination. A hotspot requires review and is a separate classification. |
| Defender for Cloud / other cloud tools | Azure/resource IDs, recommendations and affected instances, environment, public exposure, cloud security controls, responsible team, waiver scope, status and expiration, scan/workload onboarding or removal. |
| Splunk / audit tools | For a logging-related change or onboarding, verify expected security events, forwarding/destination and sample observations, monitoring coverage and operational owner. Keep sample counts and rates scoped to evidence. |
| Additional endpoint or container tools | Assess coverage and findings only where applicable. Verify image/package and platform applicability, asset onboarded status, and owning team. |

### Grouping format

Group by **within/outside permitted remediation timeframes**, responsible party, then severity (Critical, High, Medium, Low). Use the same definitions and units as the dashboard. Keep vulnerabilities distinct from hotspots and configuration recommendations. Combine similar repetitive entries only when status, owner, severity, applicability and treatment agree; preserve instance counts and earliest observed dates or date ranges. List KEVs distinctly with linked CVE, applicable deadline, instances, exposure and owner status. Reconcile all subtotals with the source export. See [vulnerability condensing prompt](SIA_vulnerability_condensing_prompt.md).

### What "remediated" means

| Evidence available | Suitable wording |
|---|---|
| Team has a work item or scheduled maintenance | "The team stated remediation is scheduled for [date]. Completion is pending." |
| Maintenance window passed, finding still appears | "The finding remains present in the latest available [date] scan. The team is confirming implementation status." |
| Owner confirmed installation date, scan predates fix | "The [owner] confirmed installation of [update] on [date], after the latest scan on [date]. Closure remains pending scan validation." |
| Spreadsheet says fixed, no install date | "The report identifies [update] as the fix. Actual installation date and closure remain pending confirmation." |
| Later cumulative patch supersedes original fix | "The platform owner reported remediation via [confirmed update] on [date]." Verify supersedence and actual package before naming an earlier KB as installed. |
| Successful scoped post-change scan no longer detects finding | "The finding was no longer identified in the [date] post-remediation scan." Verify coverage and asset identity first. |
| Asset decommissioned | "The owner confirmed removal of [scoped asset] on [date]. Related findings are attributable to that retired asset." Verify retirement and distinguish from remaining assets. |
| No response yet | "The team was notified on [date]; disposition remains pending." Keep the condition if applicable. |

Last observed is a scanner observation date, never an inferred install date. Distinguish remediation status, verification status and accepted risk. Do not claim a patch was installed solely because an update exists or is scheduled. If a reviewer asks "when", answer the actual implementation date and identify who confirmed it.

### Application-team note and formal disposition

Place short team responses directly under the associated finding/group. Write what was reported, the reason, date and plan when available. Use a separate ISD comment for independent technical research or qualification.

- Suspected false positives require the appropriate formal Findings Review Request with instance-level justification. A team's suspicion or pending submission does not establish a formal disposition. Validate the scope of any approval; remediate findings confirmed valid.
- Security hotspots require review of the actual implementation and relevant protections. A hotspot may be safe after review, require correction, or warrant approved risk treatment. If an existing security control was disabled, verify what compensating controls or architecture establish safety and/or confirm the restoration plan. Track ticket and timeline when available.
- For a waiver/exception, verify approval state, exact finding/recommendation, asset or scope, expiration, remediation/compensating-control requirements, and owner. A submitted request, an expired waiver, or "should be covered" cannot establish accepted risk. Use the appropriate waiver process for applicable outstanding findings when required.
- When a finding is apparently vendor-managed or platform-owned, establish where the vulnerable component resides and who can remediate it. Ask the relevant platform owner only for unresolved facts. Preserve independent tracking even when the finding does not affect the CR.
- Check KEV status against [CISA's catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) or its [official data mirror](https://github.com/cisagov/kev-data). Verify applicable deadline with current governing guidance and vulnerability management staff, including exposure, asset-specific treatment and any accelerated response or forensic triage obligations. Use the current authorized standards (including applicable departmental requirements and CISA directives) for decisions, rather than assuming a uniform deadline. Immediately escalate an unresolved applicable overdue KEV or exposure requiring urgent action. Do not treat conditional approval as an exception.

## 5. Infrastructure and firewall changes

The following change-specific checks are analyst aids. Apply according to the actual change; do not make every item a condition on every CR.

### Firewall rule, port and network changes

- Verify the approved change form matches the CR, business justification, environment, direction, source, destination, protocol, port(s), expected service, ownership and requested duration. Identify changes to reachability or segmentation.
- Establish whether the rule creates new inbound/outbound access, allows public exposure, broadens a trusted boundary, modifies routing, or removes unnecessary reachability. Use least privilege and only the permitted endpoints/ports. Avoid inferring internet exposure from a rule alone; validate the actual effective path.
- Verify encryption in transit where applicable. Protocol/port alone does not establish TLS, certificate trust, or authorization. For database connectivity, confirm whether server or client configuration enforces encryption and validates the certificates.
- Validate expected allowed and denied flows, affected service dependencies, change/rollback plan, current vendor support/security fixes when adjusting the firewall software, and monitoring/log continuity as warranted.
- Note security benefits of closing unused paths when evidence supports the change. Avoid claiming that removing a firewall automatically reduces exposure; the effect depends on remaining controls and routes.

**Generic observation:** The proposed rule will allow [authorized traffic] between [roles of originating and receiving systems] for [purpose]. [Evidence-supported encryption or boundary observation]. Restrict access to the approved source, destination and required ports.

### Firewall or network appliance decommissioning

- Establish which firewall/appliance, environment, functions and interfaces are being retired, whether it is active, redundant, or already disabled, and what approved change replaces its functions if needed.
- Verify dependencies, upstream/downstream routing, NAT, VPN tunnels, firewall policy objects, security groups/ACLs, DNS, load balancers, monitoring and failover as applicable. Identify shared resources that must remain. Confirm equivalent protections and expected traffic before retirement when a replacement is required.
- Check platform-owner confirmation of any applicable vulnerability, KEV, end-of-support state and remaining exposure pending removal. If a device cannot be patched, follow applicable authorized isolation/shutdown/escalation guidance; a future decommission plan is not completed mitigation.
- Verify the approved decommission checklist, change completion, traffic validation, removal of obsolete rules/objects/management access, inventory and security-tool retirement, and data/configuration retention or sanitization requirements.
- Separate **already decommissioned** from **scheduled for retirement** and from **disabled pending formal decommissioning**. State which are confirmed and which require evidence. Do not remove findings for assets that will survive the CR.

**Generic condition:** Coordinate with the responsible infrastructure team to complete the applicable firewall decommissioning steps, validate continued required network security controls, and notify ISD following completion so inventory and security monitoring records can be updated.

### Server, VM, cloud resource and application decommissioning

Use [server decommissioning section guide](../server-decommissioning/2026-12-15/SIA_public_research_and_section_guide.md) and the [generic template](../templates/server-decommissioning/2026-12-16/SIA_Copy_Paste_Template.md).

- Validate scope against authoritative inventory and the correct decommission checklist. Record hostname/DNS, environment, operating system, resource group, virtual network/subnet, resource type and owner when required in the actual review.
- Verify unused/dependency status; distinguish prototyping, legacy code, modernization, current production service, and replacement assets. Confirm the migration/functional dependencies are complete and there is no unintended effect on continuing systems.
- Identify dedicated disks, snapshots, backup artifacts, interfaces, addresses, DNS, firewall objects and related cloud resources. Verify planned disposition and preserve shared components still required.
- Determine applicable records retention, data migration, privacy, media disposition and sanitization requirements. Never infer that test data can be deleted without review. Use [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) guidance alongside applicable organizational requirements.
- Follow applicable inventory and security-tool retirement steps and validate closure. Resources in scope for later CRs remain tracked independently. Verify ownership and the dates of retirement/remediation.
- For replacement/onboarding, verify inventory, supported baseline, vulnerability scanning, endpoint/cloud controls, audit forwarding, access/identity and network configuration as applicable. Pure retirement does not automatically require replacement-server onboarding.
- State positive security impact when removal of genuinely unused infrastructure reduces the attack surface. Outstanding or historical findings must be attributed to the correct environment and asset. Scope analysis, control changes, and removal evidence drive the recommendation.

### Other infrastructure/configuration changes

- For cloud migrations, new integrations, service onboarding, GPO changes, identity and access changes, certificates, or logging updates, compare current and target state. Identify new exposure, authorization boundaries, inherited controls, residual dependencies and operational continuity.
- Verify implementation status with evidence. Proposed GPO, firewall, configuration, logging and other control updates remain plans until confirmed.
- Check relevant baseline, external endpoints, trust/certificate configuration, least privilege, audit, backup, rollback, privacy/data movement and tooling. Choose questions tailored to the actual delta and likely impact.
- Use relevant [NIST firewall guidance](https://csrc.nist.gov/pubs/sp/800/41/r1/final), [security-focused configuration management](https://csrc.nist.gov/pubs/sp/800/128/upd1/final), and the current approved standards. Avoid blanket control or compliance claims.

## 6. Decisions and conditions

Conditions should be narrowly traceable to a substantive finding, known unresolved risk, control validation, or documented applicable requirement. They should give the team a practical action, its scope, and expected evidence/timing where established. Reviewers and governing requirements determine final disposition; the examples are not automatic approval rules.

| Situation | Response |
|---|---|
| Minor release, no identified security impact, no applicable unresolved issue warranting a condition | Consider approval, subject to reviewer concurrence. Do not manufacture observations or conditions merely to fill the template. |
| Applicable outstanding findings, waiver/finding review pending, lifecycle gap, or validation/remediation commitment needed | Consider conditional approval if permitted. Carry a targeted condition and rationale. |
| Unresolved overdue KEV, urgent exposure, unacceptable risk, required evidence missing, or policy prohibits proceeding | Escalate to the responsible owner/reviewer immediately and follow the required disposition. Do not assume conditional approval is permissible. |
| Existing active approved waiver covers exact applicable scope | Document acceptance and remaining obligations; avoid duplicating a resolved condition unless action is still needed. |
| Owner reports remediation after the last scan | Record reported implementation and pending validation. Retain or modify condition based on actual residual requirements rather than declaring validated closure. |
| Finding is unrelated to modified functionality, but remains open in the environment | Keep it accurately classified and track independently when appropriate; do not claim it was introduced or fixed by the CR. Consider any enterprise obligations that still affect system authorization or approval. |

**Reusable condition language (adapt to actual evidence and approved template)**

- "The application team should submit an ISD Findings Review Request for the [number and severity] [tool] vulnerabilities identified as potential false positives." Identify the exact finding group. Use the authorized AppSec process. Avoid applying this condition to unrelated hotspots or all findings.
- "The application team shall review the [specific] SonarQube security hotspot, document its disposition, and remediate where required." For known unsafe behavior or applicable remediation obligation, specify the correction and timeline per approved requirements.
- "The application team must provide periodic updates to VPMWG regarding progress to replace the following confirmed end-of-support software..." List the actual unsupported branches/dates (see section 3).
- "Coordinate with the [responsible owner] to complete [specific remediation] and verify closure via applicable security tooling." Include timing when established or required.
- "Coordinate with the responsible owner to complete applicable decommissioning and disposition requirements, and notify ISD upon completion for inventory and security-tool updates."
- "Validate that the [modified workflow/function] preserves existing access restrictions and auditability before production deployment," where the change plausibly affects them.

Keep standard ongoing enterprise remediation obligations separate from tailored conditions. Retain required wording and links from the approved template, including applicable departmental vulnerability remediation and CISA requirements. Do not invent deadlines or replace the organization's governing requirements.

## 7. Communications and reviewer feedback

Read the latest correspondence, prior CR, approved records and applicable dashboards before asking questions. Use the current change record as the authority for scope. Prior SIA drafts help identify recurring issues, but cannot confirm current state.

- Ask a short, targeted question about an exact discrepancy (patch date, scoped asset, version, support coverage, waiver status, target release, dependency, or specific hotspot) that could affect the decision or reviewer understanding.
- Consolidate open questions into one message. If a prior answer exists, restate it and ask only for confirmation of the missing fact. Consult internal vulnerability, AppSec, monitoring, or platform specialists when they can verify it.
- Do not require all future upgrade target versions when a release does not include them. If a reviewer asks about an inherited end-of-support risk, record current versions, lifecycle, status/timeline and ownership, and ask for genuinely missing information.
- When remediation appears after a planned window, compare scan and actual implementation dates. Ask whether work was completed and when, or remains in progress and what the expected timeline is.
- When a team describes a false positive, obtain or track formal review. When it describes deferred remediation, ask for exact affected finding, outstanding work, reason and applicable timeline only when not already established.
- For each reviewer comment, track requested clarification, source, specific text to replace, new evidence/date, condition impact, and status. Close feedback only when the supporting evidence and updated text match.

### Message patterns

**Patch status:** Hi [name], I'm working on the [release] SIA. The [finding] was last observed on [date], and the report lists [update] as the fix. Could you confirm when the applicable update was implemented? If remediation is still in progress, what is the anticipated completion date? Thank you!

**Version question:** Could you confirm the currently deployed and proposed [component] patch versions for this release? If the target is an older supported release, is there a compatibility or testing constraint preventing adoption of [linked newer version]?

**Deferred remediation and EOL:** Thank you for the update. Could you confirm which software upgrade efforts are affecting the [finding] remediation timeline and their current status? If you are referring to the upgrades previously outlined, are those timelines still accurate?

**Review feedback reply:** Thanks for the feedback. I updated the [finding] note to reflect the confirmed remediation date, verified the relevant lifecycle dates and planned upgrade timing, and narrowed the condition to [specific finding group].

## 8. Final quality check and briefing

- [ ] Correct CR, release identifier, change type, date, ATO metadata, system/environment, scope and source.
- [ ] Proposed changes described accurately. Future activities clearly separated.
- [ ] Concise security observations address real change impacts. No fabricated observations.
- [ ] Current/proposed/recommended versions explicit; all material links and CVE severities, fixes, applicability, KEV statuses and lifecycle dates verified.
- [ ] Existing software discussed due to a finding or deferral received lifecycle analysis. Timing compared against support deadlines. Supported branches distinguished from EOL branches, commercial support and runtime distribution qualified.
- [ ] Scope/date/coverage/counts/owner confirmed by tool; vulnerabilities separate from hotspots; KEVs independently checked; remediation dates and post-fix validation status explicit.
- [ ] Team statements reflect what owners actually said; planned work, pending review, approved waiver, completed change and confirmed closure are distinct.
- [ ] Conditions individually traceable, scoped, concise; confirmed EOL tracking identifies only appropriate branches; standing template requirements retained.
- [ ] Infrastructure disposition, dependencies, surviving resources, exposure, records, monitoring and inventory addressed where relevant.
- [ ] Relevant privacy/authorization/control statements supported. Applicable unresolved risk and required escalation identified. All reviewer comments resolved or clearly tracked.
- [ ] Final copy has no unfilled working placeholders or unsupported claims. Check official links and dates again. Ensure correct markings and approved storage.

For short leadership briefings, cover the change, why it matters, material security observations, outstanding vulnerability status, conditions, and recommendation rationale. Anticipate the reader asking: Which version is actually deployed? Is it still supported? When will it become unsupported? Is the relevant vulnerability truly remediated? Who owns the action? Does it affect this release? What is the next milestone?

## Related references

- [Software version and CVE standard](SIA_security_observations_version_CVE_standard.md)
- [Vulnerability grouping](SIA_vulnerability_condensing_prompt.md)
- [Server decommissioning guide](../server-decommissioning/2026-12-15/SIA_public_research_and_section_guide.md)
- [Server decommissioning copy-ready template](../templates/server-decommissioning/2026-12-16/SIA_Copy_Paste_Template.md)
- [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
- [Microsoft product lifecycle search](https://learn.microsoft.com/lifecycle/)
- [CISA KEV official data mirror](https://github.com/cisagov/kev-data)
- [NVD vulnerability database](https://nvd.nist.gov/vuln/search)

**Maintenance:** Add future reviewer feedback as general lessons with supporting public references where appropriate. Keep the guide concise and distinguish confirmed recurring reviewer expectations from suggested review checks. Update the detailed version standard when lifecycle or advisory research conventions change.
