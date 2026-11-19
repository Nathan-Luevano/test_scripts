# STARS FNA AVS: Read-only Azure Resource Graph and Evidence Collection Playbook

**Prepared:** 2026-11-19  
**Audience:** ISD security engineering / STARS handoff owner  
**Current environment:** STARS on FNA Azure VMware Solution (AVS), not DISC PaaS  
**Purpose:** Identify Azure-visible scope, establish what is and is not visible, and route missing evidence to the correct control owner without making unsupported findings.

> **Limitations:** These are read-only inventory queries; they **do not** assess whether a security control is fully implemented. Azure Resource Graph only queries resources in scopes where the signed-in user has sufficient read access. Guest VMs, Apache ModSecurity configuration, VMware NSX policies, and VMware virtual appliances often require vCenter, NSX, Arc, network-operations, or application-team evidence. Never interpret an empty result as proof a resource or control is absent.

## Access walkthrough (do this before running any control query)

1. Open https://portal.azure.com and verify the correct FNA organizational **directory/tenant** under **Directories + subscriptions**. Do not switch to an unrelated tenant to search for STARS.
2. Open **Subscriptions**. Identify which subscriptions are available to your account and whether the FNA AVS platform or shared networking scope appears. If there are none, request read-only scope access from the subscription owner or ask the AVS infrastructure owner to run the queries and return approved evidence.
3. Open **Resource Graph Explorer** from Azure Portal search. Inspect selected subscription scope in the Explorer; only authorized subscriptions will be included.
4. Run Q01 first to confirm what you can actually see. Then Q02/Q03 for AVS inventory, Q04/Q05 for network/WAF, Q06 for native storage, Q07 for public IPs, and Q08 for broader resource coverage.
5. Record the **tenant/directory, permitted subscription names, query date, number of rows, and missing scopes** in the evidence tracker. Export only approved/redacted metadata. Do not publish private IP addresses, sensitive resource identifiers, credentials, vulnerability details, or internal diagrams to GitHub.

**Interpreting no results:** Wrong tenant, insufficient RBAC, a filter excluding shared subscription(s), or a VMware-internal/non-ARM resource can all produce an empty list. Microsoft notes that Azure VMware Solution guest VMs are not visible as ordinary Azure VMs unless integrated through Arc or other enabled services.

## Q01. What subscriptions are visible?

```kusto
ResourceContainers
| where type =~ "microsoft.resources/subscriptions"
| project
    subscriptionName = name,
    subscriptionId,
    state = tostring(properties.state)
| order by subscriptionName asc
```

**Meaning:** A scope inventory of subscriptions visible in Resource Graph. The absence of the STARS subscription means *the querying identity cannot confirm whether it is in scope*, not that STARS is absent.

## Q02. Find AVS private clouds and Arc/VMware-linked resources

```kusto
Resources
| where type in~ (
    "microsoft.avs/privateclouds",
    "microsoft.hybridcompute/machines",
    "microsoft.connectedvmwarevsphere/vcenters",
    "microsoft.connectedvmwarevsphere/virtualmachines"
)
| project
    name, type, subscriptionId, resourceGroup, location, id
| order by type asc, name asc
```

**Meaning:** This can reveal AVS private cloud resources and selected Arc-connected servers or VMware entities. It does not prove that all STARS guest VMs are registered with Arc or visible to the user's Azure identity. **Use vCenter inventory** and/or the asset-management system as the primary source of truth for STARS's actual VM list. Restrict output to approved channels.

## Q03. AVS private cloud overview (no change operations)

```kusto
Resources
| where type =~ "microsoft.avs/privateclouds"
| extend
    provisioningState = tostring(properties.provisioningState),
    networkBlock = tostring(properties.networkBlock)
| project
    name, subscriptionId, resourceGroup, location,
    provisioningState, networkBlock
```

**Meaning:** A visible AVS private cloud alone does not prove STARS is deployed there. Confirm the workload inventory and business ownership separately. Do not infer a WAF, endpoint security, TLS or SIEM configuration from this result.

## Q04. Identify possible shared Azure ingress/WAF/network resources

```kusto
Resources
| where type in~ (
    "microsoft.network/applicationgateways",
    "microsoft.network/applicationgatewaywebapplicationfirewallpolicies",
    "microsoft.network/frontdoors",
    "microsoft.network/frontdoorwebapplicationfirewallpolicies",
    "microsoft.cdn/profiles",
    "microsoft.cdn/profiles/securitypolicies",
    "microsoft.network/azurefirewalls",
    "microsoft.network/networksecuritygroups",
    "microsoft.network/loadbalancers"
)
| project name, type, subscriptionId, resourceGroup, location
| order by type asc, name asc
```

**Meaning:** Results are merely candidates to map to STARS ingress. **No result does not disprove Apache ModSecurity**, which lives in a web-server configuration, or third-party WAF/perimeter devices managed outside ARM. A Cisco ASA or NSX firewall is **not by itself** proof of an HTTP-aware Layer 7 WAF.

## Q05. Inspect visible Application Gateway WAF configuration

```kusto
Resources
| where type =~ "microsoft.network/applicationgateways"
| extend
    skuTier = tostring(sku.tier),
    inlineWafEnabled = tostring(properties.webApplicationFirewallConfiguration.enabled),
    inlineWafMode = tostring(properties.webApplicationFirewallConfiguration.firewallMode),
    attachedWafPolicy = tostring(properties.firewallPolicy.id)
| project
    name, subscriptionId, resourceGroup,
    skuTier, inlineWafEnabled, inlineWafMode, attachedWafPolicy
```

**Meaning:** Empty fields can occur when WAF settings are defined through attached policies or other configuration locations. Verify **the actual policy association, Prevention vs Detection, effective routes and protected hostnames** in the owning gateway configuration. Do not claim STARS traffic is protected merely because a WAF resource exists elsewhere.

## Q06. Are Azure-native Storage Accounts present in visible subscriptions?

```kusto
Resources
| where type =~ "microsoft.storage/storageaccounts"
| extend
    publicNetworkAccess = tostring(properties.publicNetworkAccess),
    allowBlobPublicAccess = tostring(properties.allowBlobPublicAccess)
| project
    name, subscriptionId, resourceGroup,
    publicNetworkAccess, allowBlobPublicAccess, location
```

**Meaning:** The reviewer believes STARS has no separately used native Azure storage accounts. Confirm this with actual STARS system ownership and the correct subscription coverage. Even if the Azure Storage-specific row is Not Applicable, **AVS vSAN, VM disks, SQL files and backups** require appropriate security controls.

## Q07. Public Azure IP resources (not a complete STARS exposure inventory)

```kusto
Resources
| where type =~ "microsoft.network/publicipaddresses"
| extend
    allocatedIp = tostring(properties.ipAddress),
    attachedConfiguration = tostring(properties.ipConfiguration.id)
| project
    name, subscriptionId, resourceGroup,
    allocatedIp, attachedConfiguration
```

**Meaning:** Public IP resources may belong to the AVS edge/shared network and may not map one-to-one to public STARS applications. VMware/enterprise ingress also might not surface here. **Tenable external exposure and actual routing diagrams** are the primary evidence for what STARS endpoints are reachable.

## Q08. Inventory resource types in the authorized scope

```kusto
Resources
| summarize resourceCount = count() by subscriptionId, type
| order by subscriptionId asc, resourceCount desc
```

**Meaning:** Helps distinguish "no result because I filtered for the wrong type" from "my account has no useful subscription scope." It still cannot enumerate VMware guest/server applications that are not represented as ARM/Arc resources.

## Verification outside Resource Graph

| Control topic | Correct primary source | Evidence to save and how to use it |
|---|---|---|
| **Apache ModSecurity WAF** | STARS Apache web-server owner | Read-only effective module/rule configuration, `SecRuleEngine` mode, OWASP CRS rules/version, protected virtual hosts/OSA/ORA paths, relevant WAF audit events; verify requests traverse Apache and cannot bypass it. **On** enforces rules; **DetectionOnly** typically logs but does not block. |
| **TLS 1.3** | Authorized Invicti scan results + server/edge configuration | Per-URL scan date, negotiated protocol, certificate endpoint, final TLS terminator, backend transport. Check each public-facing web server. Windows Server 2016/2019 Schannel does not natively support TLS 1.3, but another TLS terminator may. |
| **Windows VM MDE onboarding** | SecEng / Microsoft Defender security portal + VMware/Tanium/Tenable inventories | Reconcile every in-scope **Windows guest VM** against Defender device inventory, onboarding status, recent activity and sensor health. Missing VM list goes in Additional Evidence; do not publish hostnames to public channels. |
| **Guest security / SQL Server 2022** | Tenable, Tanium, authorized SQL DBA reports | Identify which guests host SQL Server 2022, scanner coverage, vulnerability findings and patch/exception tracking. Database protection includes more than scanning: access, SQL audit, encryption and backups. |
| **AVS infrastructure baseline / audit** | AHS/AVS infrastructure owner and Splunk | Confirm inheritance of hardening, firewall/IDS, platform logs and platform scanning; obtain current attestation/scope. Do not ask the STARS app team to implement provider-owned infrastructure controls. |
| **Application/SIEM/Auditable Events** | ISD Splunk + approved 2023 Auditable Events Form | If the sole finding is that form confirmation is pending, document that **once** under Auditable Events and cross-reference it in other rows. Do not mark other controls Partial solely for the same open form. |
| **Password policy & device posture** | OCIO ICAM/eAuthentication owner, UV/Jonathan | Establish actual inherited access policy, population and exceptions; prefer a completed observation over future-tense wording when implemented. |
| **Public access** | Tenable external exposure + FNA AVS routing | List confirmed exposed interfaces, assess whether intended, verify firewall restrictions and rationale. Do not infer a gap from a justified publicly accessible production endpoint. |

## Evidence tracker template

| Field | Example |
|---|---|
| Checklist item | #15 Web Application Firewall |
| Scope | STARS Production OSA, ORA, other applicable public web applications |
| Evidence system | Apache effective configuration / WAF logs |
| Responsible owner | STARS web admin (confirmation), AVS network owner (ingress) |
| Source reference and date | Approved internal evidence link + date |
| What was actually observed | ModSecurity enabled in blocking mode, relevant virtual hosts have rules |
| Remaining question | Whether any production endpoints bypass protected routes |
| Review disposition | Verified / Inherited / Confirmation pending / Specific evidence gap / No response recorded |
| Next owner action | Obtain scoped route map or finalize |
| Status change approved by | Reviewer name/date, only after review |

## Official technical references

- [Azure Resource Graph overview and read-access requirement](https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview)
- [Azure Resource Graph query language and supported resource tables](https://learn.microsoft.com/en-us/azure/governance/resource-graph/concepts/query-language)
- [Microsoft AVS management/monitoring: guest VM visibility and Arc](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/azure-vmware/eslz-management-and-monitoring)
- [Arc-enabled VMware vSphere in Azure VMware Solution](https://learn.microsoft.com/en-us/azure/azure-vmware/deploy-arc-for-azure-vmware-solution)
- [Azure VMware Solution syslogs](https://learn.microsoft.com/en-us/azure/azure-vmware/configure-vmware-syslogs)
- [ModSecurity official documentation](https://modsecurity.org/docs/)
- [ModSecurity configuration and engine mode](https://modsecurity.org/docs/3-reference-manual/3-2-configuration-directives/)
- [Microsoft Schannel TLS protocol support](https://learn.microsoft.com/en-us/windows/win32/secauthn/protocols-in-tls-ssl--schannel-ssp-)
- [Microsoft Defender for Endpoint device inventory](https://learn.microsoft.com/en-us/defender-endpoint/machines-view-overview)

**Do not run intrusive scans or change firewall, WAF, TLS, logging or identity settings as part of the checklist review without the necessary system-owner authorization.**
