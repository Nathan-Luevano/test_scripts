# DG SIA: ISD Security Observations

**Change Request:** CR202609301653  
**Application:** Dietary Guidelines (DG) public website  
**Scope:** Azure Web Apps to Azure KWAPS migration  
**Evidence reviewed through:** October 7, 2026

## ISD Security Observations

- **Migration and traffic routing:** The change migrates the DG public website from Azure Web Apps (FNS0206) to Azure KWAPS (FNS1801), with the public DNS/CNAME routing for `www.dietaryguidelines.gov` changing from Akamai to Azure Front Door. The planned cutover date was October 14, 2026.

- **Early DNS change and outage:** On October 7, 2026, website monitoring reported failed HTTP checks returning **404**. The application team reported that Lumen changed the CNAME to KWAPS ahead of schedule, causing the outage. To restore service, the team proceeded with the KWAPS switchover ahead of the planned date and **before CCB approval**. The final recovery status and timing were not established by the information reviewed.

- **Security logging:** ISD confirmed with the application team that DG logs were being correctly ingested into Splunk. Log coverage following the early cutover should be validated against the production configuration.

- **Application scanning:** DG has been onboarded to Invicti, and identified findings are addressed in the SIA's vulnerability summary. Applicable SonarQube scan coverage/results had not been confirmed; onboarding alone does not establish that the correct DG codebase is being scanned.

- **Nessus / KWAPS bastion hosts:** The application team reported **30 outstanding Nessus findings** that are not directly remediable by the team. Of these, **28 OpenSSL-related findings** are expected to be addressed by an updated Tanium release pending CEC approval; the remaining **two findings** require Microsoft patching. Remediation has not been verified by a subsequent scan.

- **Microsoft Defender for Cloud:** The application team acknowledged existing Defender findings and stated that remediation tracking is underway, with work expected to begin in early November 2026. Some remediation may require coordination with Kenny Yoon after his return to the project.

- **Container security:** Defender for Cloud reported **318 container vulnerability occurrences** across two DG registries (**159 in each**), comprising **40 Critical, 108 High, 126 Medium, and 44 Low** occurrences. These are vulnerability occurrences, not necessarily unique CVEs.

- **SOLR and retained images:** The application team stated that many container findings relate to **SOLR 9.10.1** and that approval is being pursued for **SOLR 10.0.0** to address numerous findings. The team also noted that older container images still retained in the registries may be contributing to scan counts even where those images are no longer deployed. Neither remediation nor image removal has been verified.

## Review Notes

These observations distinguish confirmed scan results and monitoring evidence from application-team statements. They do not establish that the outstanding findings have been remediated or that the early production cutover received retroactive CCB approval. Detailed approval conditions are maintained separately in the SIA.
