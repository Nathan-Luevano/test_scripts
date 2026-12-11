# NAC Security Engineering Checklist: Reviewer Feedback Cell Replacements

**Date:** 2026-12-11

**Scope:** Only the 12 reviewer feedback items. Draft for reviewer review; no changes to unrelated rows, implementation narratives or Technical Party POC Updates. Column L = PROD initial validation; M = Pre-Prod initial validation; N/O = technical party responses. Row numbers use the existing October 15 mapping; confirm the workbook has not shifted.

**Evidence limitation:** Both supplied exports display the Pre-Prod folder and matching aggregate results. Treat the labeled Pre-Prod export as preliminary evidence; PROD-specific results are not independently established. Confirm the selected subscription and rerun or retrieve the correct PROD export before closing. The supplied exports are configuration summaries, not evidence of effective traffic routing or all service settings. The wording below intentionally avoids raw resource identifiers, screenshots and exact environment inventories.

**Paste instructions:** Copy the text under each cell only. Status suggestions and internal follow-ups are outside the cells. Action Required is reserved for specific application team responses. Do not issue conditional questions until the prerequisite internal check is complete.

## 8. Encryption in Transit (row 9)

**L9 | PROD**

2026-12-11 ISD: ISD understands that a configured minimum TLS version of 1.2 does not prevent negotiation of TLS 1.3 where supported. PROD-specific configuration validation is pending confirmation of the Azure export scope.

**M9 | Pre-Prod**

2026-12-11 ISD: ISD identified a minimum TLS version of 1.2 for Storage Accounts, Cosmos DB and Event Hubs. HTTPS-only is enabled for the identified App Services and deployment slots. TLS 1.0 and 1.1 are disabled in APIM frontend and backend settings. A minimum TLS version of 1.2 does not preclude TLS 1.3 where supported. App Service minimum TLS settings were not returned and will be validated internally.

**Status guidance:** Retain existing Fully Implemented status provisionally; TLS 1.2 minimum alone is not a deficiency. Verify remaining settings internally.

**ISD internal follow-up:** Confirm PROD scope and App Service/SCM minimum TLS settings in the portal; no TLS 1.3 question to application team.

## 14. Firewall/IDS/IPS (row 15)

**L15 | PROD**

2026-12-11 ISD: ISD understands that Azure APIM, access control lists and WAFs are utilized for boundary protection. APIM without WAF coverage in all instances was previously discussed with ISD, considering cost and the adequacy of other security measures. PROD-specific configuration validation is pending.

**M15 | Pre-Prod**

2026-12-11 ISD: ISD identified Azure APIM, Network Security Groups, Application Gateways and WAF policies. Access control lists are also used for boundary protection, per prior ISD discussions. APIM without WAF coverage in all instances was previously discussed with ISD, considering cost and the adequacy of other security measures.

**Status guidance:** Partially Implemented, per reviewer recommendation; confirm prior validation.

**ISD internal follow-up:** Retrieve prior validation and supporting ISD discussion. Do not infer dedicated IDS/IPS from APIM or NSGs.

## 15. Web Application Firewall (row 16)

**L16 | PROD**

2026-12-11 ISD: ISD understands that NAC PROD web applications and APIs are externally facing and utilized by state agencies. WAF coverage and alternative measures for APIM were previously discussed with ISD. PROD-specific WAF configuration validation is pending.

**M16 | Pre-Prod**

2026-12-11 ISD: ISD identified Azure Front Door and Application Gateway WAF policies, including enabled policies in Prevention mode. NAC Pre-Prod web applications and APIs are externally facing and utilized by state agencies. WAF coverage and alternative measures for APIM were previously discussed with ISD.

**Status guidance:** Partially Implemented, provisional; verify effective WAF coverage.

**ISD internal follow-up:** Confirm policy associations and applicability of disabled policies internally. Remove the internal-versus-external question.

## 16. Least Privilege for IAM (row 17)

**L17 | PROD**

2026-12-11 ISD: ISD will review Azure RBAC role assignments and applicable privileges through existing Azure read access to validate least privilege for NAC PROD. PROD-specific export validation is pending.

**M17 | Pre-Prod**

2026-12-11 ISD: ISD identified Azure RBAC role assignments at the subscription, resource group and resource levels. Most role names were not resolved by the Resource Graph query. ISD will review the applicable roles and privileges through Azure IAM to validate least privilege.

**Status guidance:** Retain existing status until permissions are evaluated.

**ISD internal follow-up:** Azure Subscription > Access control (IAM) > Role assignments. Review roles, privileges and scopes; ask for business justification only if needed.

## 23. Storage Security (row 24)

**L24 | PROD**

2026-12-11 ISD: ISD understands that NAC utilizes Azure Storage Accounts and that network access requirements may be driven by the cloud architecture. PROD-specific configuration validation is pending.

Action Required: Application Team, please confirm whether the existing Storage Account network access configurations, where public access is required, are due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column N.

**M24 | Pre-Prod**

2026-12-11 ISD: ISD identified secure transfer enforcement, disabled anonymous blob access and private endpoint connection records for Azure Storage Accounts. Network access restrictions are configured for most accounts; some have a default network action of Allow.

Action Required: Application Team, please confirm whether the existing Storage Account network access configurations allowing public network access are due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending review; consider Partially Implemented once scope and protections are verified.

**ISD internal follow-up:** Verify PROD scope, effective network settings where publicNetworkAccess was not returned, and private endpoint approval status. Public access is not anonymous access.

## 24. Database Security (row 25)

**L25 | PROD**

2026-12-11 ISD: ISD confirmed that Azure Cosmos DB supports private endpoints. PROD-specific database networking configuration validation is pending.

Action Required: Application Team, please confirm whether continued use of public endpoints for Azure Cosmos DB, where applicable, is due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column N.

**M25 | Pre-Prod**

2026-12-11 ISD: ISD identified Azure Cosmos DB accounts configured with a minimum TLS version of 1.2, IP and virtual network restrictions, and private endpoint connection records. Public network access remains enabled. Azure Cosmos DB supports private endpoints.

Action Required: Application Team, please confirm whether continued use of public endpoints for Azure Cosmos DB is due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending review; consider Partially Implemented once scope and protections are verified.

**ISD internal follow-up:** Confirm PROD scope and private endpoint approval. Inventory also includes Azure SQL; Cosmos DB evidence does not establish SQL configuration.

## 25. Limiting Public Access (row 26)

**L26 | PROD**

2026-12-11 ISD: ISD understands that NAC PROD web applications and APIs are externally facing and utilized by state agencies. Certain Azure resources require public endpoints to support application functionality. PROD-specific configuration validation is pending.

Action Required: Application Team, please confirm whether public network access for supporting Azure resources, where applicable, is required by the NAC Azure cloud architecture and operational requirements. Please provide a response in Technical Party POC Updates, column N.

**M26 | Pre-Prod**

2026-12-11 ISD: ISD understands that NAC Pre-Prod web applications and APIs are externally facing and utilized by state agencies. Certain Azure resources require public endpoints to support application functionality. ISD identified public network access settings and private endpoint connection records for supporting Azure resources.

Action Required: Application Team, please confirm whether public network access for supporting Azure resources is required by the NAC Azure cloud architecture and operational requirements. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending rationale and effective access verification.

**ISD internal follow-up:** Consolidate with Storage and Database questions where practical; enabled public network access is not proof of unrestricted access.

## 31. Code Repository (row 32)

**L32 | PROD**

2026-12-11 ISD: ISD understands that NAC utilizes FNA GitHub for source code management. ISD will confirm this with the AppSec team.

**M32 | Pre-Prod**

2026-12-11 ISD: ISD understands that NAC utilizes FNA GitHub for source code management. ISD will confirm this with the AppSec team.

**Status guidance:** Retain existing status until AppSec confirms repository use.

**ISD internal follow-up:** Confirm with Dom or JP before sending questions. After confirmation, replace both cells with: ISD confirmed with the AppSec team that NAC utilizes FNA GitHub for source code repository management.

## 33. DevSecOps Tools (row 34)

**L34 | PROD**

2026-12-11 ISD: ISD understands that NAC utilizes FNA GitHub for source code management, pending confirmation with AppSec.

Action Required: Application Team, please confirm whether any additional DevSecOps tools are utilized in support of NAC PROD development and deployment, in addition to FNA GitHub. Please provide a response in Technical Party POC Updates, column N.

**M34 | Pre-Prod**

2026-12-11 ISD: ISD understands that NAC utilizes FNA GitHub for source code management, pending confirmation with AppSec.

Action Required: Application Team, please confirm whether any additional DevSecOps tools are utilized in support of NAC Pre-Prod development and deployment, in addition to FNA GitHub. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status until tool utilization is confirmed.

**ISD internal follow-up:** Issue the Action Required text after internal GitHub confirmation. One shared response is sufficient if tooling is identical.

## 36. PII Storage and Protection (if applicable) (row 37)

**L37 | PROD**

2026-12-11 ISD: ISD understands that PII is reported to be protected and encrypted. A configured minimum TLS version of 1.2 does not prevent TLS 1.3 negotiation where supported. PROD-specific TLS configuration validation is pending.

**M37 | Pre-Prod**

2026-12-11 ISD: ISD understands that PII is reported to be protected and encrypted. Applicable Azure resources reviewed have a minimum TLS version of 1.2. This does not preclude TLS 1.3 negotiation where supported. The query results do not independently establish which resources contain PII.

**Status guidance:** Retain existing status and prior non-TLS analysis.

**ISD internal follow-up:** Replace only the prior TLS-related observation if other current ISD PII analysis is present; retain independently established non-TLS evidence. No new TLS 1.3 question.

## 48. Alert Email Address (row 49)

**L49 | PROD**

2026-12-11 ISD: ISD will coordinate with the ISD Splunk team to identify the email distribution list utilized for NAC PROD Splunk alerts.

**M49 | Pre-Prod**

2026-12-11 ISD: ISD will coordinate with the ISD Splunk team to identify the email distribution list utilized for NAC Pre-Prod Splunk alerts.

**Status guidance:** Retain existing status until confirmed.

**ISD internal follow-up:** Confirm with Hunter or Celeste. After confirmation use: ISD confirmed that [distribution list] is utilized for NAC [environment] Splunk alerts. Action Required: Application Team, please confirm that this email distribution list remains accurate. Please provide a response in Technical Party POC Updates, column N (PROD) or O (Pre-Prod).

## 50. Other (API Key Rotation) (row 51)

**L51 | PROD**

2026-12-11 ISD: ISD understands that NAC API keys are rotated on a two-year schedule, as previously indicated. ISD will coordinate with the RMF team to confirm whether the applicable ISAs reflect this schedule.

**M51 | Pre-Prod**

2026-12-11 ISD: ISD understands that NAC API keys are rotated on a two-year schedule, as previously indicated. ISD will coordinate with the RMF team to confirm whether the applicable ISAs reflect this schedule.

**Status guidance:** Retain existing status pending RMF confirmation.

**ISD internal follow-up:** Ask Mike Chapman whether ISAs specify annual or two-year rotation. If annual, ask for status of aligning the agreements with the two-year schedule, including renewal timing. Do not imply formal approval until verified.

## References

- Reviewer feedback dated 2026-10-29 and prior checklist row mapping: `nac_prod_preprod_checklist_review_2026-10-15.md`.
- Supplied Azure Resource Graph Q1-Q8 screenshots, reviewed 2026-12-11. Raw exports not included in repository.
- [Microsoft Learn: Azure Storage minimum TLS](https://learn.microsoft.com/azure/storage/common/transport-layer-security-configure-minimum-version)
- [Microsoft Learn: Azure Cosmos DB Private Link](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints)
