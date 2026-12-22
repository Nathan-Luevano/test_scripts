# test_scripts

Working scripts, security engineering notes, data-call materials, and Security Impact Analysis (SIA) references.

## Folder organization

| Folder | Contents |
|---|---|
| [sia/](sia/) | Change request write-ups, SIA presentation guides, reusable SIA tools |
| [security-engineering/](security-engineering/) | NAC validation, STARS notes, Zero Trust assessments and evidence |
| [data-calls/](data-calls/) | NAC/STARS data-call working notes and maturity responses |
| [scripts/](scripts/) | Standalone automation, including the Excel VBA dashboard macro |

## SIA

- **[SIA review and drafting playbook](sia/tools/SIA_review_and_drafting_playbook.md)** - Start here for change scope, reviewer expectations, lifecycle analysis, vulnerability evidence, conditions, infrastructure reviews and concise wording.
- [Software version, CVE and lifecycle standard](sia/tools/SIA_security_observations_version_CVE_standard.md)

- [PSTTT public research and section guide (2026-12-09)](sia/psttt/2026-12-09/SIA_public_research_and_section_guide.md)

New SIA reference files use `sia/<application>/<YYYY-MM-DD>/` (review date). Historical references have been moved into dated folders using the original file creation commit dates. Update any saved bookmarks. Keep completed internal SIAs and confidential evidence in approved locations.

- [2026-12-09 MEMS NextGen public research and section guide](sia/mems-nextgen/2026-12-09/SIA_public_research_and_section_guide.md)
- [2026-12-09 SIA public research and section guide](sia/alert/2026-12-09/SIA_public_research_and_section_guide.md)
- [RFS Release 41.1 SIA review](sia/rfs/2026-10-28/RFS_41.1_SIA_Review.md)
- [DG observations](sia/dg/2026-10-08/DG_ISD_Security_Observations.md)
- [DG presentation preparation](sia/dg/2026-10-08/DG_SIA_Presentation_Prep.md)
- [FBG presentation preparation](sia/fbg/2026-10-08/FBG_SIA_Presentation_Prep.md)
- [SIA vulnerability condensing prompt](sia/tools/SIA_vulnerability_condensing_prompt.md)
- [SIA security section generator](sia/tools/generate_SIA_security_section.py)

**Generator note:** `sia/tools/generate_SIA_security_section.py` looks for `app_aliases.yaml` and `list_template.docx` alongside the script and uses local `Vulnerability Data/` and `Generated SIAs/` directories. Those supporting files are not included in this repository. Empty folders are tracked with `.gitkeep`. Do not commit confidential vulnerability exports or produced SIAs without approval.

## Security engineering

- [NAC checklist walkthrough](security-engineering/nac/nac_check.md)
- [NAC checklist notes](security-engineering/nac/checklist_notes_nac.md)
- [NAC production/preproduction review](security-engineering/nac/nac_prod_preprod_checklist_review_2026-10-15.md)
- [NAC validation data](security-engineering/nac/data/)
- [STARS security checklist notes](security-engineering/stars/stars.md)
- [CISA Zero Trust devices assessment](security-engineering/zero-trust/cisa-zero-trust-devices-nac-stars.md)
- [Zero Trust NAC/STARS evidence audit](security-engineering/zero-trust/zero_trust_nac_stars_evidence_audit_2026-10-08.md)

## Data calls

- [NAC/STARS Zero Trust maturity data-call draft](data-calls/zero_trust_maturity_nac_stars.md)
- [NAC data-call notes](data-calls/nac_data_call_notes.md)

## Scripts

- [Arcfield Excel dashboard macro](scripts/excel/Arcfield_Dashboards.bas)

## Repository maintenance

Existing files were moved into topic folders without changing their content. File paths have changed, so bookmarks or scripts referencing old root-level paths must be updated. Git history retains the original versions and the reorganization commit.
