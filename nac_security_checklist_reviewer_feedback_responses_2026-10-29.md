# NAC Security Engineering Checklist: Responses to Reviewer Feedback

**Date:** October 29, 2026  
**Systems:** NAC Production and NAC Pre-Production (Azure PaaS)  
**Purpose:** Proposed response to the reviewer's 12 feedback items, with follow-up validation and checklist update guidance.

> **Status:** Draft for team review. The statements below distinguish documented configurations from items requiring confirmation. Do not mark a checklist control fully implemented, partially implemented, or not applicable solely because a platform supports a feature. Preserve any previously approved ISD exception or compensating-control determination.

## Polished response to reviewer

Thank you for reviewing the NAC checklist and providing detailed feedback. We have addressed each item below and identified the validations needed before updating the checklist.

### 1. Encryption in Transit

**Proposed response:** Agreed. We will clarify that TLS 1.2 is the **minimum configured TLS version** for applicable Azure PaaS resources and does not necessarily prevent a TLS 1.3 connection. The public NAC endpoint was observed negotiating TLS 1.3, so the prior concern should not be characterized as a vulnerability solely on the basis of the Azure minimum TLS setting. We will verify the TLS configurations for applicable public-facing and backend connections in Production and Pre-Production.

**What to validate:** The actual Azure TLS setting and which resource it applies to; where TLS terminates; HTTPS-only enforcement; negotiated versions for frontend and internal/backend paths. A certificate alone does not establish the negotiated TLS version.

**Disposition:** Revise initial observation; validate remaining connections.

### 2. Firewall / IDS / IPS

**Proposed response:** Agreed. NAC uses Azure API Management (APIM), access-control lists and WAF protections for boundary security. The checklist also identifies an APIM WAF exception. Before proposing **Partially Implemented**, we will review the prior ISD validation and any accepted compensating controls or formally approved exceptions to determine the appropriate implementation status.

**What to validate:** Prior ISD decision and approval; architecture and boundary protection for each endpoint; APIM access restrictions; WAF associations; current exception status.

**Disposition:** Review prior decision and supporting evidence before revising the status.

### 3. Web Application Firewall (WAF)

**Proposed response:** Agreed. NAC Production and Pre-Production provide external-facing web applications and APIs used by authorized state agencies. We will remove the question asking whether NAC is intended to be an internal application. The remaining validation will focus on the deployed WAF coverage, protections applied to relevant web and API endpoints, and the documented justification for the APIM exception.

**What to validate:** Public endpoint inventory; listener-to-backend route; WAF policy and Detection/Prevention mode; documented APIM exception and compensating controls.

**Disposition:** Correct inaccurate question; reconcile coverage and historical exception.

### 4. Least Privilege

**Proposed response:** Our intent is to verify that permissions assigned to NAC users, administrators and service identities are appropriate for their responsibilities, rather than merely requesting a list of additional roles. We will first review the Azure RBAC assignments, scope and privileged-access configurations accessible through our read permissions. We will contact the application team only when business justification or application-specific permissions cannot be established from existing evidence.

**What to validate:** Entra/Azure RBAC, role assignment scopes, PIM if applicable, managed identities, service principals, application-level roles, privileged approvals and access reviews.

**Disposition:** Perform internal read-only review first; request only missing application-specific information.

### 5. Storage Security

**Proposed response:** We will verify the current Azure Storage networking configuration and determine whether public-network access is necessary for NAC's architecture. Where public access is enabled, we will assess the restrictions already in place and ask whether the design is driven by application requirements, dependencies, operational considerations or cost. The review will distinguish an accessible public endpoint from unrestricted or anonymous data access.

**What to validate:** Storage account public network access settings, firewall allowlists, private endpoints, anonymous blob access, secure transfer, encryption and diagnostic settings.

**Disposition:** Validate the actual configuration and document the rationale or approved exception where needed.

### 6. Database Security

**Proposed response:** Microsoft Azure Cosmos DB supports Private Endpoints and configuration that disables public network access. We will determine whether the NAC database accounts actually use private connectivity or public endpoints with restrictive firewall controls. If public access is enabled, we will ask the application team to explain the architectural, operational or cost considerations and whether a Private Endpoint solution has been assessed.

**What to validate:** Relevant database service and SKU; Cosmos DB account networking, publicNetworkAccess, IP/VNet restrictions, private endpoint connections, identity/authentication and database-specific security settings. Do not assume every NAC database is Cosmos DB without inventory evidence.

**Disposition:** Validate actual database resources and connectivity; request a design justification only when necessary.

### 7. Limiting Public Access

**Proposed response:** Agreed. We understand that NAC web applications and APIs in Production and Pre-Production are intentionally externally accessible to authorized state agencies. The checklist should acknowledge that functional requirement. Our validation will instead determine whether public exposure is limited to required entry points and whether databases, storage and supporting resources have appropriate network and access restrictions.

**What to validate:** Necessary public endpoints; authorized external users and state-agency access; gateway/APIM/WAF flow; public accessibility and private networking of backend services.

**Disposition:** Correct the initial assumption; assess least-required exposure rather than requiring all endpoints to be private.

### 8. Code Repository

**Proposed response:** We understand NAC uses FNA GitHub for source-code management. We will first confirm this with Dom or JP before asking the NAC application team any repository questions. Once confirmed, we will record the existing repository implementation and request only any outstanding security/access evidence.

**What to validate:** Internal confirmation of FNA GitHub; repository/project scope, ownership, authorized users, branch protection and secrets scanning as applicable.

**Disposition:** Verify internally before contacting the application team.

### 9. DevSecOps

**Proposed response:** Following confirmation of the FNA GitHub implementation, we will identify the additional DevSecOps tools integrated into NAC's development and deployment workflows. We will account for the existing SonarQube, Invicti and CI/CD capabilities and determine whether other tools or security gates are implemented.

**What to validate:** CI/CD platform, pipeline security gates, SAST/DAST runs, dependency and secret scanning, infrastructure-as-code controls and security exception workflow.

**Disposition:** Confirm existing tools and request only missing integration or enforcement evidence.

### 10. PII Storage and Protection

**Proposed response:** We will apply the corrected TLS interpretation from Encryption in Transit and remove any suggestion that a TLS 1.2 minimum prevents TLS 1.3 use. We will review PII protection independently for encryption at rest, data access, storage security and related handling requirements, rather than treating transport TLS alone as evidence of comprehensive PII protection.

**What to validate:** PII data-store inventory, encryption at rest, access controls, transport paths, test-data safeguards and applicable privacy requirements.

**Disposition:** Correct TLS language; separately validate data protections.

### 11. Alert Email Address

**Proposed response:** We will coordinate with Hunter and Celeste to identify the email distribution addresses currently configured for NAC Splunk alerts. Once identified, we will document the distribution addresses in the checklist and ask the NAC application team to confirm that they remain accurate for Production and Pre-Production.

**What to validate:** Actual Splunk alert recipients, mailbox/distribution-list owner, environment-specific differences, current routing and delivery testing.

**Disposition:** Internal confirmation first, then targeted application-team confirmation.

### 12. API Key Rotation / Interconnection Security Agreements

**Proposed response:** We will coordinate with Mike Chapman, the RMF point of contact for NAC, to confirm whether the current Interconnection Security Agreements (ISAs) specify **annual** or **two-year** API-key rotation. If annual rotation remains the approved requirement, we will request the status and expected timeline for formally updating the agreements to the proposed two-year schedule, including whether changes will be incorporated as agreements come up for renewal. Until an updated agreement is approved, we will continue to reference its existing requirement.

**What to validate:** Current signed ISA(s), required rotation interval, keys/interfaces in scope, any approved exception, documented proposed change and the RMF/ISA update timeline.

**Disposition:** Obtain authoritative ISA language and amendment status; do not treat the proposed two-year period as formally approved until documented.

---

## Consolidated action and owner tracker

| # | Review item | Immediate action | Primary person/team to consult | Status |
|---|---|---|---|---|
| 1 | Encryption in Transit | Correct TLS wording; verify Azure/frontend/backend settings | Azure infrastructure / ISD | Open |
| 2 | Firewall/IDS/IPS | Locate prior ISD decision and APIM exception | ISD reviewer / network team | Open |
| 3 | WAF | Confirm coverage and exception; remove internal-only question | Azure network/security | Open |
| 4 | Least Privilege | Review Azure role scopes and privileges | ISD / IAM / application team if needed | Open |
| 5 | Storage Security | Inspect network configuration and public-access justification | Azure infrastructure / app team if needed | Open |
| 6 | Database Security | Inspect Cosmos DB or other actual database networking | Azure database / app team if needed | Open |
| 7 | Limiting Public Access | Document intended external access and least-required exposure | NAC application / Azure networking | Open |
| 8 | Code Repository | Confirm FNA GitHub before external inquiry | Dom or JP | Open |
| 9 | DevSecOps | Confirm non-GitHub tools and pipeline controls | DevOps / AppSec | Open |
| 10 | PII Storage and Protection | Correct TLS interpretation and validate separate PII protections | App team / privacy / Azure | Open |
| 11 | Alert Email Address | Identify actual Splunk distribution addresses | Hunter and Celeste; app team confirms | Open |
| 12 | API Key Rotation | Verify ISA requirement and amendment plans | Mike Chapman (RMF POC) | Open |

## Suggested ISD checklist handling

The NAC checklist has separate **Initial Validation Results** columns for Production and Pre-Production. Keep the application team's implementation narratives unchanged until the relevant owners confirm a correction. Use a dated validation statement and add **Action Required** only for a specific missing response.

**Validated observation template:**

> **2026-10-29 ISD:** Review of [configuration, document or approved exception] indicates [precise observed result] for NAC [PROD / Pre-Prod]. [Any limitation that remains.]

**Application-team follow-up template:**

> **2026-10-29 ISD:** [What the checklist or existing evidence states.]
>
> **Action Required:** Application Team, please confirm [specific configuration, justification, or completed change], and provide [specific supporting artifact or explanation]. Please respond in Technical Party POC Updates, column [N for PROD / O for Pre-Prod].

**Decision rule:** An Azure feature being available does not prove that it has been enabled or enforced for NAC. Conversely, public-facing NAC web applications and APIs are expected; public accessibility alone is not a security finding. Record the **actual configuration**, business requirement and compensating protections, then determine whether the checklist status should change.

## Read-only Azure checks

### Find relevant Cosmos DB accounts

```kusto
Resources
| where type =~ "microsoft.documentdb/databaseaccounts"
| extend publicAccess = tostring(properties.publicNetworkAccess)
| extend privateEndpointCount =
    array_length(properties.privateEndpointConnections)
| project name, subscriptionId, resourceGroup,
          publicAccess, privateEndpointCount
```

**Interpretation:** This can help locate Cosmos DB resources within subscriptions visible to the query account. A null or missing property must not be interpreted as proof of no control. Check the actual account Networking and Private Endpoint settings. Public-network access can also be restricted by firewall settings; it is not synonymous with anonymous data access.

### Review App Service TLS minimums

```kusto
Resources
| where type =~ "microsoft.web/sites"
| project id, name, subscriptionId, resourceGroup
```

Use the actual App Service/Function App **Configuration → General settings** and relevant gateway/APIM policy settings to verify the minimum incoming TLS version and HTTPS-only status. Confirm each connection path separately if a gateway terminates TLS.

## Technical reference points

- [Microsoft Learn: TLS overview for Azure App Service](https://learn.microsoft.com/en-us/azure/app-service/overview-tls)
- [Microsoft Learn: Configure private endpoints for Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints)
- [Microsoft Learn: Configure IP firewall in Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-firewall)
- [Microsoft Learn: Azure Resource Graph overview](https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview)

**Evidence boundary:** These Microsoft references describe platform capabilities. They are not a substitute for inspecting NAC Production and Pre-Production configuration or checking prior ISD-approved architecture and exception decisions.
