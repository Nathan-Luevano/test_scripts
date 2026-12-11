# Focused Azure configuration validation runbook

Read-only, generic Azure Resource Graph (ARG) queries for a targeted review of transport encryption, network boundary controls, WAF, RBAC, storage, database networking and public access. No environment data is embedded. Run only in an approved tenant with authorized read access. Do not commit query results, screenshots or organizational information to this repository. Keep all evidence in the approved work environment. Share only information explicitly authorized for external disclosure, even if aggregated.

## Run instructions

1. Open the authorized Azure Government portal (https://portal.azure.us). Search for **Resource Graph Explorer** in the global search bar.
2. Open the query editor. Select **Scope** and choose only the production subscription. If production and nonproduction share a subscription, additionally select the approved resource groups in Scope if supported, or insert a local filter `| where resourceGroup in~ ('<approved-group>')` immediately after the Resources line for Q1-Q7. For Q8, use the subscription scope and review group-level applicability locally; do not blindly filter the authorization table by resourceGroup.
3. Run each numbered code block independently: replace the previous query, click **Run query**, inspect **Results**. Run Q1 first to check scope and service types; then Q2-Q8. Retain the exact results locally with query number and timestamp. Download CSV only to approved storage if necessary.
4. Change Scope to the preproduction subscription and repeat. Include applicable shared ingress/security resources in a separately labeled local run if they are outside the environment scope. Do not count shared resources as independently deployed in each environment.
5. No rows, blank fields, errors, unavailable resource types, or missing permissions = unverified, not proof of absence or compliance. ARG is indexed management-plane metadata, not an effective access or live TLS test. If a query fails, retain its query number and sanitized error locally; do not export raw error details externally.

All queries return counts and selected settings only, not resource names, resource IDs, principals, IP addresses, hostnames, secrets or full policy payloads. Counts can still be restricted information.

## Q1 - Service inventory / scope check
Confirms whether the relevant services appear in the selected scope. Compare with the approved inventory locally; this is not a complete inventory assessment.

```kusto
Resources
| summarize resourceCount=count() by type
| order by type asc
```

## Q2 - TLS and secure transfer
Addresses Encryption in Transit and the TLS portion of PII Storage and Protection. Minimum TLS is a floor, not the highest supported or negotiated protocol.

```kusto
Resources
| where type in~ ('microsoft.web/sites','microsoft.web/sites/slots','microsoft.storage/storageaccounts','microsoft.documentdb/databaseaccounts','microsoft.keyvault/vaults','microsoft.eventhub/namespaces','microsoft.servicebus/namespaces')
| extend minTLS=case(type startswith 'microsoft.web/sites',tostring(properties.siteConfig.minTlsVersion),type =~ 'microsoft.documentdb/databaseaccounts',tostring(properties.minimalTlsVersion),tostring(properties.minimumTlsVersion))
| extend scmTLS=iff(type startswith 'microsoft.web/sites',tostring(properties.siteConfig.scmMinTlsVersion),'N/A'), secureTransfer=case(type startswith 'microsoft.web/sites',tostring(properties.httpsOnly),type =~ 'microsoft.storage/storageaccounts',tostring(properties.supportsHttpsTrafficOnly),'N/A')
| extend minTLS=iff(isempty(minTLS),'Not returned',minTLS), scmTLS=iff(isempty(scmTLS),'Not returned',scmTLS), secureTransfer=iff(isempty(secureTransfer),'Not returned',secureTransfer)
| summarize resourceCount=count() by type,minTLS,scmTLS,secureTransfer
| order by type asc
```

For missing applicable settings, inspect App Service > Settings > Configuration / General settings (main and SCM), Storage account > Configuration, Cosmos DB > Settings > Account settings. For APIM use Q5 and the portal protocol settings. For other applicable services identified in Q1, use their service-specific portal settings. Check sovereign-cloud support in official docs; do not infer TLS 1.3 is disabled or proven enabled solely from a 1.2 minimum. If actual negotiated versions are required, consult approved existing logs or authorized internal validation, not this query.

## Q3 - Storage networking
Addresses Storage Security and Limiting Public Access. Firewall rule counts are not effective access proof. An approved private connection does not necessarily disable the public endpoint.

```kusto
Resources
| where type =~ 'microsoft.storage/storageaccounts'
| extend publicNetwork=tostring(properties.publicNetworkAccess), defaultAction=tostring(properties.networkAcls.defaultAction), ipRules=array_length(properties.networkAcls.ipRules), vnetRules=array_length(properties.networkAcls.virtualNetworkRules), bypass=tostring(properties.networkAcls.bypass), anonymousBlob=tostring(properties.allowBlobPublicAccess), privateConnections=array_length(properties.privateEndpointConnections)
| summarize resourceCount=count() by publicNetwork,defaultAction,ipRules,vnetRules,bypass,anonymousBlob,privateConnections
```

Portal fallback: Storage account > Networking. Verify approved private endpoint status in Private endpoint connections. Null counts mean unknown; zero means the indexed array is empty. Business rationale for any remaining public access (architecture, cost, operational needs) must be obtained from the owner or existing approved documentation.

## Q4 - Cosmos DB networking
Addresses Database Security and Limiting Public Access. Cosmos DB supports Private Link; confirm the relevant API, cloud and configuration.

```kusto
Resources
| where type =~ 'microsoft.documentdb/databaseaccounts'
| extend publicNetwork=tostring(properties.publicNetworkAccess), vnetFilter=tostring(properties.isVirtualNetworkFilterEnabled), ipRules=array_length(properties.ipRules), vnetRules=array_length(properties.virtualNetworkRules), privateConnections=array_length(properties.privateEndpointConnections)
| summarize resourceCount=count() by publicNetwork,vnetFilter,ipRules,vnetRules,privateConnections
```

Portal fallback: Cosmos DB account > Networking > Public access / Private access. Verify private endpoint approval and selected network restrictions. Do not interpret a public endpoint as unrestricted without reviewing the ACL configuration. Confirm architectural rationale separately.

## Q5 - APIM and App Service boundary settings (two separate runs)
Addresses Firewall/IDS/IPS, WAF, Limiting Public Access and APIM legacy TLS settings.

```kusto
Resources
| where type =~ 'microsoft.apimanagement/service'
| extend publicNetwork=tostring(properties.publicNetworkAccess), vnetType=tostring(properties.virtualNetworkType), tier=tostring(sku.name), privateConnections=array_length(properties.privateEndpointConnections)
| extend frontendTLS10=tostring(properties.customProperties['Microsoft.WindowsAzure.ApiManagement.Gateway.Security.Protocols.Tls10']), frontendTLS11=tostring(properties.customProperties['Microsoft.WindowsAzure.ApiManagement.Gateway.Security.Protocols.Tls11']), backendTLS10=tostring(properties.customProperties['Microsoft.WindowsAzure.ApiManagement.Gateway.Security.Backend.Protocols.Tls10']), backendTLS11=tostring(properties.customProperties['Microsoft.WindowsAzure.ApiManagement.Gateway.Security.Backend.Protocols.Tls11'])
| summarize resourceCount=count() by tier,publicNetwork,vnetType,privateConnections,frontendTLS10,frontendTLS11,backendTLS10,backendTLS11
```

```kusto
Resources
| where type in~ ('microsoft.web/sites','microsoft.web/sites/slots')
| extend publicNetwork=tostring(properties.publicNetworkAccess), defaultAction=tostring(properties.siteConfig.ipSecurityRestrictionsDefaultAction), ruleCount=array_length(properties.siteConfig.ipSecurityRestrictions), privateConnections=array_length(properties.privateEndpointConnections)
| summarize resourceCount=count() by type,publicNetwork,defaultAction,ruleCount,privateConnections
```

Portal follow-up: APIM > Security > Protocols + ciphers (menu may differ); review frontend/backend settings. APIM > APIs > applicable API > Design > inbound processing: verify presence and applicability of IP filtering or equivalent ACLs at global/product/API/operation scopes locally without copying policy content. App Service > Networking > Access restrictions: verify default action and rule applicability. A rule count is not proof of restriction. Blank protocol properties do not establish defaults. APIM is not itself a general-purpose IDS/IPS.

## Q6 - Public access summary
Addresses Limiting Public Access. Reconcile with Q3-Q5 and the approved ingress design, and use Q1 to identify any additional applicable services.

```kusto
Resources
| where type in~ ('microsoft.web/sites','microsoft.web/sites/slots','microsoft.storage/storageaccounts','microsoft.documentdb/databaseaccounts','microsoft.keyvault/vaults','microsoft.appconfiguration/configurationstores','microsoft.apimanagement/service','microsoft.eventhub/namespaces','microsoft.servicebus/namespaces','microsoft.sql/servers','microsoft.sql/managedinstances','microsoft.datafactory/factories','microsoft.synapse/workspaces')
| extend publicNetwork=tostring(properties.publicNetworkAccess)
| summarize resourceCount=count() by type,publicNetwork=iff(isempty(publicNetwork),'Not returned',publicNetwork)
| order by type asc
```

Do not treat blank values as Disabled. Public access settings are not proof of actual internet reachability. Verify service-specific firewall and public-entry requirements locally.

## Q7 - WAF / boundary inventory (two separate runs)
Addresses Firewall/IDS/IPS and WAF. First identify relevant resources, then policy modes. A policy's existence does not establish traffic coverage.

```kusto
Resources
| where type in~ ('microsoft.apimanagement/service','microsoft.network/applicationgateways','microsoft.network/frontdoors','microsoft.cdn/profiles','microsoft.cdn/profiles/securitypolicies','microsoft.network/azurefirewalls','microsoft.network/networksecuritygroups','microsoft.network/firewallpolicies')
| summarize resourceCount=count() by type
| order by type asc
```

```kusto
Resources
| where type in~ ('microsoft.network/frontdoorwebapplicationfirewallpolicies','microsoft.network/applicationgatewaywebapplicationfirewallpolicies')
| extend mode=tostring(properties.policySettings.mode), state=case(type =~ 'microsoft.network/frontdoorwebapplicationfirewallpolicies',tostring(properties.policySettings.enabledState),tostring(properties.policySettings.state))
| summarize policyCount=count() by type,mode,state
```

Required local portal cross-check: Front Door > Security policies / WAF associations; Application Gateway > Web application firewall and listener/path associations; APIM inbound policies and App Service access restrictions (Q5). Check actual public web/API routes, associated enabled policy and prevention/detection mode, and document any previously approved alternative controls. Classic or shared ingress and inline gateway WAF may not appear as separate policies. Do not equate an inventory with complete WAF or IDS/IPS coverage. Review prior validation and exception documentation internally.

## Q8 - Azure RBAC role and scope summary
Addresses Least Privilege. This query joins role definition metadata to assignments, returning role labels, principal categories, scope classes and counts. Unknown roles must be reconciled in IAM locally.

```kusto
AuthorizationResources
| where type =~ 'microsoft.authorization/roleassignments'
| extend roleKey=tolower(extract('([^/]+)$',1,tostring(properties.roleDefinitionId))), scopeText=tolower(tostring(properties.scope)), principalType=tostring(properties.principalType)
| extend scopeClass=case(isempty(scopeText),'Unknown',scopeText startswith '/providers/microsoft.management/managementgroups/','Management group',scopeText matches regex '^/subscriptions/[^/]+$','Subscription',scopeText matches regex '^/subscriptions/[^/]+/resourcegroups/[^/]+$','Resource group','Other / resource')
| summarize assignmentCount=count() by roleKey,scopeClass,principalType
| join kind=leftouter (
    AuthorizationResources
    | where type =~ 'microsoft.authorization/roledefinitions'
    | extend roleKey=tolower(extract('([^/]+)$',1,id)), roleName=tostring(properties.roleName)
    | summarize roleName=any(roleName) by roleKey
) on roleKey
| extend roleName=iff(isempty(roleName),'Unresolved role',roleName)
| summarize assignmentCount=sum(assignmentCount) by roleName,scopeClass,principalType
| order by roleName asc
```

Portal: Subscription > Access control (IAM) > Role assignments; check Owner, Contributor, User Access Administrator, Role Based Access Control Administrator, custom roles, inherited assignments and applicable resource groups. Review individual authorization need and PIM/group membership only in authorized tools. ARG scope may omit inherited assignments; role presence or counts cannot establish least privilege. If custom role labels contain internal identifiers, do not disclose them. If the join fails or returns unresolved roles, use portal IAM rather than exporting raw IDs.

## Minimal return / local validation record

For each environment record scope verified (yes/no), run date, and Q1-Q8 completion status. Keep raw results locally. If approved to share externally, communicate only the minimum non-sensitive conclusions below, not actual system security posture unless specifically authorized:

- Q1: scope/inventory reconciled? any applicable service type not covered?
- Q2: minimum TLS interpretation corrected? applicable unknowns resolved? no claim of negotiated TLS.
- Q3/Q4: networking settings reviewed? public access business justification still needed? private endpoint capability verified?
- Q5/Q6: public entry points and service ACLs reconciled? remaining business rationale needed?
- Q7: WAF associations and alternative controls reviewed? prior validation status verified?
- Q8: role and inherited scope review completed? any specific authorization rationale needed?
- Record any query failure or unresolved item as unverified.

No need to collect new backup, encryption-at-rest, diagnostics, alert-recipient or source-code data for this focused review. Repository usage, other DevSecOps tooling, alert distribution and ISA/API-key rotation require separate internal coordination.

## Microsoft references
- https://learn.microsoft.com/en-us/azure/governance/resource-graph/first-query-portal
- https://learn.microsoft.com/en-us/azure/governance/resource-graph/concepts/query-language
- https://learn.microsoft.com/en-us/azure/governance/resource-graph/reference/supported-tables-resources
- https://learn.microsoft.com/en-us/azure/app-service/tls-minimum-version
- https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-minimum-version
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints
- https://learn.microsoft.com/en-us/azure/cosmos-db/self-serve-minimum-tls-enforcement
- https://learn.microsoft.com/en-us/azure/templates/microsoft.apimanagement/service
- https://learn.microsoft.com/en-us/azure/app-service/app-service-ip-restrictions
- https://learn.microsoft.com/en-us/azure/web-application-firewall/secure-web-application-firewall

Draft queries reviewed against public documentation, not executed in a live tenant. Azure Government availability and indexed property coverage may vary.
