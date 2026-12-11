# NAC Security Engineering Checklist: Reviewer Feedback Cell Replacements

**Date:** 2026-12-11

**Scope:** Only the 12 reviewer feedback items. Draft for reviewer review; no changes to unrelated rows, implementation narratives or Technical Party POC Updates. Column L = PROD initial validation; M = Pre-Prod initial validation; N/O = technical party responses. Row numbers use the existing October 15 mapping; confirm the workbook has not shifted.

**Evidence limitation:** Both supplied exports display the Pre-Prod folder and matching aggregate results. The Pre-Prod findings below are supported by those preliminary resource results. **PROD configuration has not been independently established by these exports**; PROD paragraphs therefore describe established NAC architecture or Microsoft Azure behavior without claiming to have verified specific PROD settings. ISD should obtain correctly scoped PROD evidence outside this checklist before making a formal configuration attestation. The exports do not prove effective traffic routing, WAF association, private endpoint approval, runtime TLS negotiation or App Service/SCM minimum TLS settings. The wording below avoids raw resource IDs and screenshots.

**Required writing standard:** Each dated `ISD:` entry is an independent, declarative security observation supported by Azure configuration evidence, established architecture, directly verified facts or authoritative Azure service behavior. Do **not** cite or quote the NAC checklist as evidence for itself. Do not embed tasks, questions or 'pending validation' in dated ISD entries. Only the `Action Required:` paragraph requests specific application-team input, followed by the original response-column instruction. Do not confuse Azure service capability with verified NAC configuration, or Pre-Prod observations with unverified PROD settings. See `../ISD_CHECKLIST_WRITING_STANDARD.md`.

**Paste instructions:** Copy only the `ISD:` paragraph and any `Action Required:` paragraph in each cell. Status guidance and internal follow-ups are not part of the worksheet paste text.

## 8. Encryption in Transit (row 9)

**L9 | PROD**

2026-12-11 ISD: NAC Production applications and function services use Azure-hosted HTTPS endpoints. Azure App Service supports TLS 1.2 and TLS 1.3; a minimum permitted version of TLS 1.2 does not disable TLS 1.3 for compatible connections.

**M9 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod Storage Accounts, Cosmos DB and Event Hubs have a configured minimum TLS version of 1.2. Reviewed App Services and deployment slots require HTTPS, and APIM settings disable TLS 1.0 and 1.1. TLS 1.2 is a minimum, not a maximum, so compatible Azure endpoints also permit TLS 1.3 connections.

**Status guidance:** Retain existing Fully Implemented status provisionally; TLS 1.2 minimum alone is not a deficiency. Verify remaining settings internally.

**ISD internal follow-up:** Confirm PROD scope and check App Service/Function/SCM minimum inbound TLS settings separately in the Azure Portal or Azure CLI. Microsoft states that Azure Resource Graph does not return `siteConfig` properties; HTTPS-only is not proof of the configured minimum inbound TLS version. No TLS 1.3 question to the application team unless actual negotiated TLS 1.3 is a separate requirement.

## 14. Firewall/IDS/IPS (row 15)

**L15 | PROD**

2026-12-11 ISD: NAC Production uses Azure APIM, access control lists and WAF capabilities as boundary security measures. WAF is not present in front of every APIM instance; this exception was previously discussed with ISD in the context of cost and other protective measures.

**M15 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod contains Azure APIM, Network Security Groups, Application Gateways and WAF policies. WAF coverage does not extend to every APIM instance, consistent with the boundary-protection exception previously discussed with ISD.

**Status guidance:** Partially Implemented, per reviewer recommendation; confirm prior validation.

**ISD internal follow-up:** Retrieve prior validation and supporting ISD discussion. Do not infer dedicated IDS/IPS from APIM or NSGs.

## 15. Web Application Firewall (row 16)

**L16 | PROD**

2026-12-11 ISD: NAC Production web applications and APIs are externally accessible for authorized state-agency use. WAF coverage is included in the Azure architecture, but not every APIM instance is behind a WAF.

**M16 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod web applications and APIs are externally accessible for authorized state-agency use. Azure Front Door and Application Gateway WAF policies are present, including policies enabled in Prevention mode. Policy presence alone does not establish coverage for every endpoint.

**Status guidance:** Partially Implemented, provisional; verify effective WAF coverage.

**ISD internal follow-up:** Confirm policy associations and applicability of disabled policies internally. Remove the internal-versus-external question.

## 16. Least Privilege for IAM (row 17)

**L17 | PROD**

2026-12-11 ISD: NAC Production uses Azure-hosted resources governed by Azure RBAC. Role privileges and assignment scope determine how narrowly management access is granted; Azure supports subscription, resource-group and individual-resource scopes.

**M17 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod has Azure RBAC assignments at subscription, resource-group and resource scopes. The reviewed Resource Graph output does not resolve most role names, so the observed assignment scopes alone do not demonstrate least-privilege access.

**Status guidance:** Retain existing status until permissions are evaluated.

**ISD internal follow-up:** Azure Subscription > Access control (IAM) > Role assignments. Review roles, privileges and scopes; ask for business justification only if needed.

## 23. Storage Security (row 24)

**L24 | PROD**

2026-12-11 ISD: NAC Production uses Azure Storage Accounts. Azure Storage supports secure HTTPS transfer, network firewall restrictions and private endpoints; public network access and anonymous blob access are separate controls.

Action Required: Application Team, please confirm whether the existing Storage Account network access configurations, where public access is required, are due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column N.

**M24 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod Storage Accounts enforce secure transfer, disable anonymous blob access and have private endpoint connection records. Most reviewed accounts restrict network access; some retain a default network rule of Allow.

Action Required: Application Team, please confirm whether the existing Storage Account network access configurations allowing public network access are due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending review; consider Partially Implemented once scope and protections are verified.

**ISD internal follow-up:** Verify PROD scope, effective network settings where publicNetworkAccess was not returned, and private endpoint approval status. Public access is not anonymous access.

## 24. Database Security (row 25)

**L25 | PROD**

2026-12-11 ISD: NAC uses Azure Cosmos DB as a managed database service. Cosmos DB supports private endpoints and network-based access restrictions, so managed database hosting does not require unrestricted public network access.

Action Required: Application Team, please confirm whether continued use of public endpoints for Azure Cosmos DB, where applicable, is due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column N.

**M25 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod Cosmos DB accounts have a configured minimum TLS version of 1.2, IP and virtual-network restrictions, and private endpoint connection records. Public network access is enabled, but those settings do not establish unrestricted database access.

Action Required: Application Team, please confirm whether continued use of public endpoints for Azure Cosmos DB is due to the NAC Azure cloud architecture, operational requirements or other considerations, such as cost. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending review; consider Partially Implemented once scope and protections are verified.

**ISD internal follow-up:** Confirm PROD scope and private endpoint approval. Inventory also includes Azure SQL; Cosmos DB evidence does not establish SQL configuration.

## 25. Limiting Public Access (row 26)

**L26 | PROD**

2026-12-11 ISD: NAC Production web applications and APIs are externally facing to support state-agency use. Public web/API entry points are separate from the network-access settings protecting supporting storage and database services.

Action Required: Application Team, please confirm whether public network access for supporting Azure resources, where applicable, is required by the NAC Azure cloud architecture and operational requirements. Please provide a response in Technical Party POC Updates, column N.

**M26 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod web applications and APIs are externally facing to support state-agency use. Reviewed supporting Azure resources have public network access settings alongside private endpoint connection records; the presence of either setting alone does not establish unrestricted public reachability.

Action Required: Application Team, please confirm whether public network access for supporting Azure resources is required by the NAC Azure cloud architecture and operational requirements. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status pending rationale and effective access verification.

**ISD internal follow-up:** Consolidate with Storage and Database questions where practical; enabled public network access is not proof of unrestricted access.

## 31. Code Repository (row 32)

**L32 | PROD**

2026-12-11 ISD: NAC uses FNA GitHub for source code management.

**M32 | Pre-Prod**

2026-12-11 ISD: NAC uses FNA GitHub for source code management.

**Status guidance:** Retain existing status until AppSec confirms repository use.

**ISD internal follow-up:** Reviewer indicates NAC uses FNA GitHub; confirm repository ownership with Dom or JP using available internal access. Do not describe the original checklist as independent evidence.

## 33. DevSecOps Tools (row 34)

**L34 | PROD**

2026-12-11 ISD: NAC uses FNA GitHub as its source code repository. Code repository hosting is separate from the security scanning and enforcement capabilities used in development and deployment pipelines.

Action Required: Application Team, please confirm whether any additional DevSecOps tools are utilized in support of NAC PROD development and deployment, in addition to FNA GitHub. Please provide a response in Technical Party POC Updates, column N.

**M34 | Pre-Prod**

2026-12-11 ISD: NAC uses FNA GitHub as its source code repository. Code repository hosting is separate from the security scanning and enforcement capabilities used in development and deployment pipelines.

Action Required: Application Team, please confirm whether any additional DevSecOps tools are utilized in support of NAC Pre-Prod development and deployment, in addition to FNA GitHub. Please provide a response in Technical Party POC Updates, column O.

**Status guidance:** Retain existing status until tool utilization is confirmed.

**ISD internal follow-up:** Issue the Action Required text after internal GitHub confirmation. One shared response is sufficient if tooling is identical.

## 36. PII Storage and Protection (if applicable) (row 37)

**L37 | PROD**

2026-12-11 ISD: NAC Production handles PII using Azure-hosted application and data services. Azure provides TLS protections for supported HTTPS connections, while storage encryption, access restrictions and PII handling remain separate security controls.

**M37 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod's reviewed Storage Accounts, Cosmos DB and Event Hubs use a TLS 1.2 minimum, and reviewed App Services require HTTPS. These configurations protect transport connections but do not, by themselves, demonstrate all PII-at-rest or application-level data protections.

**Status guidance:** Retain existing status and prior non-TLS analysis.

**ISD internal follow-up:** Replace only the prior TLS-related observation if other current ISD PII analysis is present; retain independently established non-TLS evidence. No new TLS 1.3 question.

## 48. Alert Email Address (row 49)

**L49 | PROD**

2026-12-11 ISD: NAC Production uses Splunk for security event monitoring. A verified alert notification distribution address was not established by the Azure configuration evidence reviewed for this assessment.

**M49 | Pre-Prod**

2026-12-11 ISD: NAC Pre-Prod uses Splunk for security event monitoring. A verified alert notification distribution address was not established by the Azure configuration evidence reviewed for this assessment.

**Status guidance:** Retain existing status until confirmed.

**ISD internal follow-up:** Confirm with Hunter or Celeste. After confirmation use: ISD confirmed that [distribution list] is utilized for NAC [environment] Splunk alerts. Action Required: Application Team, please confirm that this email distribution list remains accurate. Please provide a response in Technical Party POC Updates, column N (PROD) or O (Pre-Prod).

## 50. Other (API Key Rotation) (row 51)

**L51 | PROD**

2026-12-11 ISD: NAC uses API keys and has a proposed two-year rotation interval. The applicable interconnection security agreement (ISA) controls the documented rotation requirement for the connected systems.

**M51 | Pre-Prod**

2026-12-11 ISD: NAC uses API keys and has a proposed two-year rotation interval. The applicable interconnection security agreement (ISA) controls the documented rotation requirement for the connected systems.

**Status guidance:** Retain existing status pending RMF confirmation.

**ISD internal follow-up:** Ask Mike Chapman whether ISAs specify annual or two-year rotation. If annual, ask for status of aligning the agreements with the two-year schedule, including renewal timing. Do not imply formal approval until verified.

## References

- Reviewer feedback dated 2026-10-29 and prior checklist row mapping: `nac_prod_preprod_checklist_review_2026-10-15.md`.
- Supplied Azure Resource Graph Q1-Q8 screenshots, reviewed 2026-12-11. Both available exports appeared Pre-Prod scoped; raw exports are not committed. Specific PROD configurations require a separately verified export.
- [Microsoft Learn: Azure App Service and Azure Functions minimum/SCM TLS](https://learn.microsoft.com/en-us/azure/app-service/tls-minimum-version)
- [Microsoft Learn: Azure Storage minimum TLS and TLS 1.3](https://learn.microsoft.com/azure/storage/common/transport-layer-security-configure-minimum-version)
- [Microsoft Learn: API Management TLS capabilities](https://learn.microsoft.com/en-us/azure/api-management/secure-api-management)
- [Microsoft Learn: Azure Cosmos DB Private Link](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints)
