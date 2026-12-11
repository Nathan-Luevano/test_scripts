# NAC Security Engineering Checklist: Reviewer Feedback Cell Replacements

**Date:** 2026-12-11

**Scope:** Only the 12 reviewer feedback items. Draft for reviewer review; no changes to unrelated rows, implementation narratives or Technical Party POC Updates. Column L = PROD initial validation; M = Pre-Prod initial validation; N/O = technical party responses. Row numbers use the existing October 15 mapping; confirm the workbook has not shifted.

**Evidence limitation:** Both supplied exports display the Pre-Prod folder and matching aggregate results. Treat the labeled Pre-Prod export as preliminary evidence; PROD-specific results are not independently established. Confirm the selected subscription and rerun or retrieve the correct PROD export before closing. The supplied exports are configuration summaries, not evidence of effective traffic routing or all service settings. The wording below intentionally avoids raw resource identifiers, screenshots and exact environment inventories.

**Required writing standard:** Every dated `ISD:` entry is declarative and limited to observations, documented statements or facts established by the cited evidence. No `ISD:` entry should say “pending confirmation,” “ISD will review,” “please confirm,” or otherwise include tasks or requests. Describe the evidence source where a fact is reported rather than independently verified. Under `Action Required:`, specify exactly what the application team must provide, followed by the unchanged response instruction (`Please provide a response in Technical Party POC Updates, column N/O.`). Internal ISD checks belong only under **ISD internal follow-up**, never inside paste-ready ISD text. Avoid assuming that cloud product capability proves resource configuration.

**Paste instructions:** Copy only the `ISD:` paragraph and any `Action Required:` paragraph in each cell. Status guidance and internal follow-ups are not part of the worksheet paste text.

## 8. Encryption in Transit (row 9)

**L9 | PROD**

2026-12-11 ISD: The NAC checklist documents HTTPS with TLS 1.2 for its application and function services. TLS 1.2 is a minimum protocol version, not a restriction preventing the use of TLS 1.3 where the Azure service supports it.

**M9 | Pre-Prod**

2026-12-11 ISD: Azure configuration results show a minimum TLS version of 1.2 for identified Storage Accounts, Cosmos DB and Event Hubs; HTTPS-only is enabled for identified App Services and deployment slots. APIM frontend and backend settings disable TLS 1.0 and 1.1. A configured minimum of TLS 1.2 permits TLS 1.3 negotiation where supported.

**Status guidance:** Retain existing Fully Implemented status provisionally; TLS 1.2 minimum alone is not a deficiency. Verify remaining settings internally.

**ISD internal follow-up:** Confirm PROD scope and App Service/SCM minimum TLS settings in the portal; no TLS 1.3 question to application team.

## 14. Firewall/IDS/IPS (row 15)

**L15 | PROD**

2026-12-11 ISD: The NAC checklist describes Azure APIM, access control lists and WAF protections as boundary security measures. The documented architecture does not include WAF coverage for APIM in all instances; this design was previously discussed with ISD in the context of cost and other protective measures.

**M15 | Pre-Prod**

2026-12-11 ISD: Azure configuration results identify APIM, Network Security Groups, Application Gateways and WAF policies. NAC documentation also identifies access control lists for boundary protection. The documented APIM design does not include WAF coverage in all instances and was previously discussed with ISD regarding cost and alternative protections.

**Status guidance:** Partially Implemented, per reviewer recommendation; confirm prior validation.

**ISD internal follow-up:** Retrieve prior validation and supporting ISD discussion. Do not infer dedicated IDS/IPS from APIM or NSGs.

## 15. Web Application Firewall (row 16)

**L16 | PROD**

2026-12-11 ISD: NAC Production web applications and APIs are externally facing for authorized state agency use. NAC documentation describes WAF protection for portions of the application boundary, with APIM excluded from WAF coverage in some instances under the previously discussed design.

**M16 | Pre-Prod**

2026-12-11 ISD: Azure configuration results identify Front Door and Application Gateway WAF policies, including policies enabled in Prevention mode. NAC Pre-Prod web applications and APIs are externally facing for authorized state agency use. NAC documentation describes an exception to WAF coverage for some APIM instances.

**Status guidance:** Partially Implemented, provisional; verify effective WAF coverage.

**ISD internal follow-up:** Confirm policy associations and applicability of disabled policies internally. Remove the internal-versus-external question.

## 16. Least Privilege for IAM (row 17)

**L17 | PROD**

2026-12-11 ISD: The NAC checklist identifies Azure-based identity and access controls and describes NAC application access testing under the assessment's access-control requirements.

**M17 | Pre-Prod**

2026-12-11 ISD: Azure Resource Graph results identify role assignments at subscription, resource-group and resource scopes. The query output does not resolve most role names; assignment scope alone does not establish whether the assigned permissions satisfy least privilege.

**Status guidance:** Retain existing status until permissions are evaluated.

**ISD internal follow-up:** Azure Subscription > Access control (IAM) > Role assignments. Review roles, privileges and scopes; ask for business justification only if needed.

## 23. Storage Security (row 24)

**L24 | PROD**

2026-12-11 ISD: NAC architecture includes Azure Storage Accounts. Storage network restrictions and private connectivity are applicable to these resources; public service endpoints and anonymous data access are separate security settings.

Action Required: Application Team, please confirm whether the existing Storage Account network access configurations, where public access is required, are due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column N.

**M24 | Pre-Prod**

2026-12-11 ISD: Azure configuration results identify secure transfer enforcement, disabled anonymous blob access and private endpoint connection records for Storage Accounts. Most identified accounts use network access restrictions; some show a default network action of Allow.

Action Required: Application Team, please confirm whether the existing Storage Account network access configurations allowing public network access are due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending review; consider Partially Implemented once scope and protections are verified.

**ISD internal follow-up:** Verify PROD scope, effective network settings where publicNetworkAccess was not returned, and private endpoint approval status. Public access is not anonymous access.

## 24. Database Security (row 25)

**L25 | PROD**

2026-12-11 ISD: The NAC checklist identifies Azure-hosted database services as part of the application architecture. Azure Cosmos DB supports private endpoints and network restrictions, including controls that limit access through public service endpoints.

Action Required: Application Team, please confirm whether continued use of public endpoints for Azure Cosmos DB, where applicable, is due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column N.

**M25 | Pre-Prod**

2026-12-11 ISD: Azure configuration results identify Cosmos DB accounts with a minimum TLS version of 1.2, IP and virtual-network restrictions, and private endpoint connection records. Public network access is enabled for the identified accounts; this does not by itself establish unrestricted database access.

Action Required: Application Team, please confirm whether continued use of public endpoints for Azure Cosmos DB is due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending review; consider Partially Implemented once scope and protections are verified.

**ISD internal follow-up:** Confirm PROD scope and private endpoint approval. Inventory also includes Azure SQL; Cosmos DB evidence does not establish SQL configuration.

## 25. Limiting Public Access (row 26)

**L26 | PROD**

2026-12-11 ISD: NAC Production web applications and APIs are intentionally externally facing to serve authorized state agencies. The need for public web/API entry points is distinct from public network exposure of supporting databases and storage services.

Action Required: Application Team, please confirm whether public network access for supporting Azure resources, where applicable, is required by the NAC Azure cloud architecture and operational requirements. Please provide a response in Technical Party POC Updates, column N.

**M26 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod web applications and APIs are intentionally externally facing to serve authorized state agencies. Azure configuration results identify both public network access settings and private endpoint connection records for supporting resources.

Action Required: Application Team, please confirm whether public network access for supporting Azure resources is required by the NAC Azure cloud architecture and operational requirements. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending rationale and effective access verification.

**ISD internal follow-up:** Consolidate with Storage and Database questions where practical; enabled public network access is not proof of unrestricted access.

## 31. Code Repository (row 32)

**L32 | PROD**

2026-12-11 ISD: Existing NAC checklist documentation identifies FNA GitHub as the source code management platform used for NAC.

**M32 | Pre-Prod**

2026-12-11 ISD: Existing NAC checklist documentation identifies FNA GitHub as the source code management platform used for NAC.

**Status guidance:** Retain existing status until AppSec confirms repository use.

**ISD internal follow-up:** Confirm with Dom or JP before sending questions. After confirmation, replace both cells with: ISD confirmed with the AppSec team that NAC utilizes FNA GitHub for source code repository management.

## 33. DevSecOps Tools (row 34)

**L34 | PROD**

2026-12-11 ISD: Existing NAC documentation identifies FNA GitHub as a source code management platform. Source code hosting and the security tools integrated into build and deployment pipelines are separate DevSecOps capabilities.

Action Required: Application Team, please confirm whether any additional DevSecOps tools are utilized in support of NAC PROD development and deployment, in addition to FNA GitHub. Please provide a response in Technical Party POC Updates, column N.

**M34 | Pre-Prod**

2026-12-11 ISD: Existing NAC documentation identifies FNA GitHub as a source code management platform. Source code hosting and the security tools integrated into build and deployment pipelines are separate DevSecOps capabilities.

Action Required: Application Team, please confirm whether any additional DevSecOps tools are utilized in support of NAC Pre-Prod development and deployment, in addition to FNA GitHub. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status until tool utilization is confirmed.

**ISD internal follow-up:** Issue the Action Required text after internal GitHub confirmation. One shared response is sufficient if tooling is identical.

## 36. PII Storage and Protection (if applicable) (row 37)

**L37 | PROD**

2026-12-11 ISD: The NAC team reports that PII in the Azure environment is protected and encrypted. The documented TLS 1.2 minimum is compatible with TLS 1.3 negotiation where supported; a minimum TLS setting alone does not establish all aspects of PII protection.

**M37 | Pre-Prod**

2026-12-11 ISD: The NAC team reports that PII in the Azure environment is protected and encrypted. Azure configuration results show a TLS 1.2 minimum for applicable identified services, which permits TLS 1.3 negotiation where supported. Transport encryption is one component of PII protection.

**Status guidance:** Retain existing status and prior non-TLS analysis.

**ISD internal follow-up:** Replace only the prior TLS-related observation if other current ISD PII analysis is present; retain independently established non-TLS evidence. No new TLS 1.3 question.

## 48. Alert Email Address (row 49)

**L49 | PROD**

2026-12-11 ISD: NAC documentation identifies Splunk alerting and an Alert Email Address control. The existing checklist materials do not identify a specific Production alert notification distribution list.

**M49 | Pre-Prod**

2026-12-11 ISD: NAC documentation identifies Splunk alerting and an Alert Email Address control. The existing checklist materials do not identify a specific Pre-Prod alert notification distribution list.

**Status guidance:** Retain existing status until confirmed.

**ISD internal follow-up:** Confirm with Hunter or Celeste. After confirmation use: ISD confirmed that [distribution list] is utilized for NAC [environment] Splunk alerts. Action Required: Application Team, please confirm that this email distribution list remains accurate. Please provide a response in Technical Party POC Updates, column N (PROD) or O (Pre-Prod).

## 50. Other (API Key Rotation) (row 51)

**L51 | PROD**

2026-12-11 ISD: NAC documentation describes a two-year API key rotation schedule. The applicable interconnection security agreements (ISAs) are the authoritative records for agreed key rotation requirements.

**M51 | Pre-Prod**

2026-12-11 ISD: NAC documentation describes a two-year API key rotation schedule. The applicable interconnection security agreements (ISAs) are the authoritative records for agreed key rotation requirements.

**Status guidance:** Retain existing status pending RMF confirmation.

**ISD internal follow-up:** Ask Mike Chapman whether ISAs specify annual or two-year rotation. If annual, ask for status of aligning the agreements with the two-year schedule, including renewal timing. Do not imply formal approval until verified.

## References

- Reviewer feedback dated 2026-10-29 and prior checklist row mapping: `nac_prod_preprod_checklist_review_2026-10-15.md`.
- Supplied Azure Resource Graph Q1-Q8 screenshots, reviewed 2026-12-11. Raw exports not included in repository.
- [Microsoft Learn: Azure Storage minimum TLS](https://learn.microsoft.com/azure/storage/common/transport-layer-security-configure-minimum-version)
- [Microsoft Learn: Azure Cosmos DB Private Link](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints)
