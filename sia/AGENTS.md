# SIA working guidance

When assisting with Security Impact Analyses in this folder, start with [the review and drafting playbook](tools/SIA_review_and_drafting_playbook.md). Use [the version and CVE standard](tools/SIA_security_observations_version_CVE_standard.md) for software upgrade research and [the decommissioning guide](server-decommissioning/2026-12-15/SIA_public_research_and_section_guide.md) for retirement work.

These are analyst drafting preferences and review aids. The current change request, verified evidence, user instructions, approved SIA template, applicable requirements and reviewer direction control the actual assessment.

- Establish the actual change scope first. Separate proposed changes from planned future work and existing vulnerability findings.
- Keep Security Observations concise and change-specific. Place scanner findings and associated owner statements under the relevant vulnerability section.
- Label current, proposed and recommended versions explicitly. Verify official release notes, material CVEs, severity, KEV status, and vendor support dates. Check relevant inherited EOL issues even when the CR contains no software upgrade.
- When the team cites EOL software work, compare each actual vendor support deadline with its planned upgrade date. Distinguish still-supported, unsupported, commercial support and uncertain distributions. Tailor VPMWG tracking to confirmed EOL software and address other risks as warranted.
- Distinguish planned or reported remediation, actual implementation date, successful post-change scan validation, and approved waiver or findings disposition. Last observed does not establish install date. Preserve exact counts and scope.
- Ask only targeted, unresolved questions that matter for the decision or reviewer clarification. Draft narrow conditions that map to the evidence and use the approved template.
- For firewall, cloud and server changes, check relevant exposure, dependencies, retirement/disposition, inventory, security tooling, and surviving resources.
- Prefer short, evidence-backed bullets and explicit dates/status. Remove analyst-only placeholders before finalizing. Do not commit controlled or customer-specific assessment material and completed internal SIAs into this repository.

Update the playbook with generalizable lessons from subsequent reviewer feedback and verify current authoritative sources before relying on dated examples.
