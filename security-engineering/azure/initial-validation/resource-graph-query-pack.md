# Azure PaaS initial validation: read-only query pack

Generic Azure Resource Graph Explorer queries. Select the authorized subscription(s) in Scope; run each separately, preferably one subscription at a time. No resource changes, network probes, credential retrieval, or app-setting dumps. Keep actual evidence, identifiers, and exports in the approved environment, not this repository. Blank fields, absent child resources, limited permissions, stale data, and unsupported provider/API versions mean **unverified**, not compliant or noncompliant. Review sovereign-cloud service availability. Queries are draft and have not been executed against Azure.

## 01 Inventory
Compare complete subscription inventory with the approved boundary, including nonproduction and DR. Run the following independently.
```kusto
Resources
| summarize resources=count() by subscriptionId, type
| order by subscriptionId asc, type asc
```
```kusto
Resources
| summarize resources=count() by subscriptionId, resourceGroup, type
| order by subscriptionId asc, resourceGroup asc
```

## 02 Network segmentation
Review VNet/subnet and NSG association counts; inspect effective controls locally where applicable.
```kusto
Resources
| where type =~ 'microsoft.network/virtualnetworks'
| mv-expand subnet=properties.subnets
| summarize subnets=count(), withNSG=countif(isnotempty(tostring(subnet.properties.networkSecurityGroup.id))) by subscriptionId
```
```kusto
Resources
| where type =~ 'microsoft.network/networksecuritygroups'
| summarize nsgs=count() by subscriptionId
```

## 03 TLS and HTTPS
Minimum version is a floor, not the negotiated version. Unknown or null requires portal/provider verification; check deployment slots, SCM, API gateway frontend/backend and other endpoints separately.
```kusto
Resources
| where type in~ ('microsoft.web/sites','microsoft.web/sites/slots','microsoft.storage/storageaccounts','microsoft.documentdb/databaseaccounts','microsoft.keyvault/vaults','microsoft.eventhub/namespaces','microsoft.synapse/workspaces')
| extend tls=case(type =~ 'microsoft.storage/storageaccounts', tostring(properties.minimumTlsVersion), type =~ 'microsoft.documentdb/databaseaccounts', tostring(properties.minimalTlsVersion), type startswith 'microsoft.web/sites', tostring(properties.siteConfig.minTlsVersion), tostring(properties.minimumTlsVersion))
| extend httpsOnly=case(type =~ 'microsoft.storage/storageaccounts',tostring(properties.supportsHttpsTrafficOnly),type startswith 'microsoft.web/sites',tostring(properties.httpsOnly),'')
| extend tls=iff(isempty(tls),'Not returned',tls), httpsOnly=iff(isempty(httpsOnly),'Not returned / N/A',httpsOnly)
| summarize resources=count() by subscriptionId,type,tls,httpsOnly
```

## 04 Storage security
Public network access, firewall default action, anonymous blob access and shared-key access are separate properties.
```kusto
Resources
| where type =~ 'microsoft.storage/storageaccounts'
| summarize resources=count() by subscriptionId, publicNetwork=tostring(properties.publicNetworkAccess), defaultAction=tostring(properties.networkAcls.defaultAction), anonymousBlob=tostring(properties.allowBlobPublicAccess), sharedKey=tostring(properties.allowSharedKeyAccess), secureTransfer=tostring(properties.supportsHttpsTrafficOnly), keySource=tostring(properties.encryption.keySource), infrastructureEncryption=tostring(properties.encryption.requireInfrastructureEncryption)
```

## 05 Database and backup
Cosmos DB supports Private Link; a private endpoint does not automatically disable the public endpoint. A missing CMK identifier is not proof of missing encryption. Backup configuration is not proof of restore testing.
```kusto
Resources
| where type =~ 'microsoft.documentdb/databaseaccounts'
| extend cmkConfigured=isnotempty(tostring(properties.keyVaultKeyUri)), publicNetwork=tostring(properties.publicNetworkAccess), vnetFilter=tostring(properties.isVirtualNetworkFilterEnabled), ipRuleCount=array_length(properties.ipRules), vnetRuleCount=array_length(properties.virtualNetworkRules)
| summarize resources=count() by subscriptionId,publicNetwork,vnetFilter,ipRuleCount,vnetRuleCount,cmkConfigured,localAuthDisabled=tostring(properties.disableLocalAuth),tls=tostring(properties.minimalTlsVersion),backupType=tostring(properties.backupPolicy.type)
```
```kusto
Resources
| where type =~ 'microsoft.documentdb/databaseaccounts'
| summarize resources=count() by subscriptionId, backupType=tostring(properties.backupPolicy.type), intervalMinutes=tostring(properties.backupPolicy.periodicModeProperties.backupIntervalInMinutes), retentionHours=tostring(properties.backupPolicy.periodicModeProperties.backupRetentionIntervalInHours), continuousTier=tostring(properties.backupPolicy.continuousModeProperties.tier)
```

## 06 Public access and private endpoints
Summarize management-plane settings, not reachability. Inspect service-specific ACL, authentication, origin restrictions, DNS and approved traffic paths locally.
```kusto
Resources
| where type in~ ('microsoft.web/sites','microsoft.web/sites/slots','microsoft.storage/storageaccounts','microsoft.documentdb/databaseaccounts','microsoft.keyvault/vaults','microsoft.appconfiguration/configurationstores','microsoft.apimanagement/service','microsoft.eventhub/namespaces','microsoft.datafactory/factories','microsoft.synapse/workspaces')
| extend publicNetwork=tostring(properties.publicNetworkAccess)
| summarize resources=count() by subscriptionId,type,publicNetwork=iff(isempty(publicNetwork),'Not returned',publicNetwork)
```
```kusto
Resources
| where type =~ 'microsoft.network/privateendpoints'
| mv-expand connection=properties.privateLinkServiceConnections
| extend targetType=tostring(split(tostring(connection.properties.privateLinkServiceId),'/')[7]), state=tostring(connection.properties.privateLinkServiceConnectionState.status)
| summarize connections=count() by subscriptionId,targetType,state
```
Manual private endpoint connections require separate portal review if not represented above.

## 07 WAF and boundary controls
Presence/mode are not coverage. Verify associations and actual routes in the portal: classic Front Door frontend hosts; Standard/Premium security policies and route domains; Application Gateway global/listener/path policies and inline WAF; API Management inbound controls and approved exceptions.
```kusto
Resources
| where type in~ ('microsoft.network/frontdoorwebapplicationfirewallpolicies','microsoft.network/applicationgatewaywebapplicationfirewallpolicies')
| summarize policies=count() by subscriptionId,type,mode=tostring(properties.policySettings.mode),state=tostring(properties.policySettings.state),enabledState=tostring(properties.policySettings.enabledState)
```
```kusto
Resources
| where type =~ 'microsoft.network/applicationgateways'
| extend policyAssociated=isnotempty(tostring(properties.firewallPolicy.id)), inlineEnabled=tostring(properties.webApplicationFirewallConfiguration.enabled), inlineMode=tostring(properties.webApplicationFirewallConfiguration.firewallMode)
| summarize gateways=count() by subscriptionId,policyAssociated,inlineEnabled,inlineMode
```

## 08 IAM
Review role assignment scope and role type internally. ARG may omit inherited assignments depending on scope filter. Portal IAM, Entra group membership, PIM and application-level RBAC are separate checks.
```kusto
AuthorizationResources
| where type =~ 'microsoft.authorization/roleassignments'
| extend scope=tostring(properties.scope), roleId=tostring(properties.roleDefinitionId)
| summarize assignments=count() by subscriptionId, principalType=tostring(properties.principalType), roleId, scope
```
Only share aggregate role categories, not scope IDs, identities or group names externally.

## 09 Monitoring and security posture
Alert existence is not evidence of delivery. Use Azure Monitor diagnostic settings per service and subscription; verify log categories, routing, actual ingestion, retention and recipient ownership separately.
```kusto
Resources
| where type in~ ('microsoft.insights/activitylogalerts','microsoft.insights/metricalerts','microsoft.insights/scheduledqueryrules','microsoft.insights/actiongroups','microsoft.operationalinsights/workspaces','microsoft.insights/components','microsoft.eventhub/namespaces')
| summarize resources=count() by subscriptionId,type,enabled=tostring(properties.enabled)
```
```kusto
Resources
| where type =~ 'microsoft.operationalinsights/workspaces'
| summarize workspaces=count() by subscriptionId,retentionDays=tostring(properties.retentionInDays)
```
```kusto
SecurityResources
| where type =~ 'microsoft.security/assessments'
| summarize assessments=count() by subscriptionId,status=tostring(properties.status.code),severity=tostring(properties.metadata.severity)
```
Use Defender portal to reconcile assessment totals, waivers and resource coverage. Workspace retention does not establish table-specific or downstream retention.

## 10 Additional verification outside ARG
- Azure portal: App Service Configuration and Authentication, APIM Protocols + ciphers and approved policies, WAF associations, Key Vault access/networking, Cosmos backup settings, IAM inherited assignments, diagnostic settings and actual alert routing.
- Security operations: confirm actual log ingestion by environment and event family; confirm approved retention and alert delivery without sending test traffic or exposing log payloads.
- AppSec: verify exact repositories, branch coverage, scan dates, gates and outstanding findings.
- Governance: validate approved interconnection, data handling, exceptions, recovery objectives, and ownership against authoritative documents. Only request business rationale, application-specific implementation and evidence that cannot be obtained internally.

## References
- https://learn.microsoft.com/azure/governance/resource-graph/reference/supported-tables-resources
- https://learn.microsoft.com/azure/governance/resource-graph/concepts/query-language
- https://learn.microsoft.com/azure/app-service/tls-minimum-version
- https://learn.microsoft.com/azure/api-management/api-management-howto-manage-protocols-ciphers
- https://learn.microsoft.com/azure/cosmos-db/self-serve-minimum-tls-enforcement
- https://learn.microsoft.com/azure/cosmos-db/how-to-configure-private-endpoints
- https://learn.microsoft.com/azure/storage/common/storage-network-security
- https://learn.microsoft.com/azure/web-application-firewall/afds/waf-front-door-policy-settings
- https://learn.microsoft.com/azure/azure-monitor/platform/diagnostic-settings
