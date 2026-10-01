| Checklist item | What you should do | Type |
|---|---|---|
| **Complete Inventory** | Defender for Cloud → Inventory. Filter Prod, export. Repeat Pre-Prod. Compare against All Resources. | SELF |
| **Network Architecture** | Network Watcher → Topology. Capture current network topology. Compare against the architecture diagram in SSP/CMP. Ask only whether the documented diagram is still the authoritative architecture. | HYBRID |
| **Auditable Events Form** | Review current diagnostic categories and logging destinations. Azure cannot prove the approved Auditable Events Form itself. Obtain the current form and compare required events against actual logging. | HYBRID |
| **Data Flow Diagrams** | Topology helps, but Azure topology does not establish application data flows. Ask for the current approved DFD and compare it with actual Azure resources. | ASK |
| **Network Segmentation** | Check VNets → Subnets → NSGs, peerings, route tables, Private Endpoints, service endpoints, APIM/App Gateway placement. Confirm Prod and Pre-Prod separation. | SELF |
| **Use of GFE for Application Development** | Azure does not tell you whether developers use GFE. Ask development management or the app owner. | ASK |
| **Change Control Board** | Activity Log can prove changes happened, but not that CCB approved them. Obtain current CR/CCB evidence and compare significant changes against Activity Log. | HYBRID |
| **Encryption in Transit** | Check each web/app endpoint and storage/database service for TLS settings. Details below. | SELF |
| **Encryption at Rest** | Check each storage/database resource and encryption configuration. | SELF |
| **PKI Management** | Check Key Vault certificates, App Gateway/Front Door certificates, App Service certificates, expiration dates and issuers. Ask only about enterprise PKI processes you cannot see. | HYBRID |
| **VM/Server Hardening** | First confirm whether VMs exist. If none exist, document N/A with inventory evidence. If they do, use Defender recommendations and Azure Policy. | SELF |
| **Cloud Platform Hardening** | Defender for Cloud → Recommendations + Regulatory compliance. | SELF |
| **Cloud Service Offerings** | Inventory proves which Azure services are used. Approval/FedRAMP authorization against your organization's approved-service list is governance evidence, not an Azure configuration check. | HYBRID |
| **Firewall/IDS/IPS** | Examine App Gateway, Azure Firewall if present, NSGs, Front Door, Private Endpoints and Defender. Do not reuse the 2025 WAF statement without checking current resources. | SELF |
| **Web Application Firewall** | Search Azure for **WAF policies**. Determine which App Gateway or Front Door it is associated with, whether enabled, mode, managed rules and exclusions. | SELF |
| **Least Privilege for IAM** | Subscription/RG/resource → Access control (IAM) → Role assignments. Check privileged assignments, groups and service principals. Then Entra/PIM if you have access. | HYBRID |
| **SSO for Cloud Access / PIV** | Check Entra integration and Conditional Access. Enterprise PIV/eAuth enforcement may require confirmation from the IAM team. | HYBRID |
| **Platform Audit Logging** | Activity Log → Export Activity Logs. Confirm diagnostic destination. Then prove recent events reached Splunk. | HYBRID |
| **Host Audit Logging** | If no VMs/hosts exist, N/A. If VMs exist, check Azure Monitor Agent, DCR, Log Analytics and OS security logging. | SELF |
| **Database Audit Logging** | Open each database/server → Security → Auditing. Check diagnostic destination and current audit state. | SELF |
| **Application Audit Logging** | App Service/Function → Diagnostic settings and Application Insights. Then ask app team only whether application-specific security events are generated. | HYBRID |
| **Endpoint Security / AV** | If no managed servers/endpoints are deployed as part of NAC, document N/A. Otherwise check Defender for Servers/MDE coverage. | SELF |
| **Storage Security** | Storage account → Networking, Configuration, Encryption, Data protection. Also check Defender for Storage. | SELF |
| **Database Security** | Database → Defender/security settings, Auditing, Networking, Authentication and Encryption. | SELF |
| **Limiting Public Access** | Check every data/app resource for public network access, firewall rules, access restrictions and Private Endpoints. Defender findings are very useful here. | SELF |
| **Web Application Scanning** | Validate in Invicti. Compare Azure's current web endpoint inventory against Invicti targets so nothing is missing. | SELF/HYBRID |
| **Operating System Vulnerability Scanning** | If no OS-managed assets exist, N/A. Otherwise Defender/Tenable evidence. | SELF |
| **Container Scanning** | Determine whether ACR/AKS/container resources exist. If not, N/A. If yes, check Defender container/image findings. | SELF |
| **Cloud Platform Security Scanning** | Defender for Cloud recommendations and policy assessments. | SELF |
| **Static Application Security Testing** | SonarQube. Check current project, latest scan, branches, scan frequency and pipeline integration. | SELF/HYBRID |
| **Code Repository** | Verify actual repository location, ownership, access control and branch protections. If you don't have repo access, ask app team. | HYBRID |
| **Security Information Event Monitoring** | Azure proves forwarding configuration. Splunk proves receipt and monitoring. Verify recent NAC events actually exist in Splunk. | HYBRID |
| **DevSecOps Tools** | Inspect Azure DevOps/Jenkins/GitHub pipeline if accessible. Confirm Invicti, SonarQube and other required security stages are actually invoked. | HYBRID |
| **Multi-Factor Authentication** | Entra Conditional Access. This is normally tenant-level IAM evidence rather than application-owned evidence. | HYBRID |
| **Password Policy** | Entra tenant control. Validate centrally or obtain IAM evidence. Do not ask the NAC developers unless NAC maintains local passwords. | HYBRID |
| **PII Storage and Protection** | First ask where PII is actually stored. Then you validate encryption, access and networking yourself for those resources. | HYBRID |
| **Federated Identity** | Review Entra enterprise application / SSO configuration. Obtain IAM confirmation for organization-wide federation if required. | HYBRID |
| **Device Posture-Based Access** | Check Conditional Access for compliant-device requirements and Intune integration. This is normally IAM/endpoint-team evidence. | HYBRID |
| **Software Asset Inventory Automation and Reconciliation** | Defender Inventory/Resource Graph validates cloud resources. If the requirement includes CMDB reconciliation, you need CMDB/process evidence too. | HYBRID |
| **Threat Hunting** | Azure/Splunk can provide data, but the hunting program belongs to ISD/SOC. Get current threat-hunting evidence from them. | ASK |
| **SDLC Security Capabilities** | Combine current Invicti, SonarQube, Defender/Tenable and pipeline evidence. Check SAST, DAST, SCA and CWPP requirements individually. | HYBRID |
| **Vulnerability Management** | Aggregate Defender, Invicti, SonarQube and Tenable. Check current findings, overdue findings, accepted risks and waivers. | SELF/HYBRID |
| **Attribute Visibility / Analytics** | Check Log Analytics, Azure Monitor, Entra logs and Defender visibility. Confirm the exact analytics required by the control. | HYBRID |
| **Identity Risk Profile** | Entra ID Protection → Risky users / Risky sign-ins / Risk detections. Usually IAM-owned. | HYBRID |
| **Automated Access Revocation** | Entra Identity Governance, Lifecycle Workflows, Access Reviews and/or PIM. Usually IAM-owned. | ASK/HYBRID |
| **Database Backup** | Open actual database resources and inspect backup retention/redundancy/PITR. | SELF |
| **Log Alerts for Policy Changes** | Monitor → Alerts → Alert rules. Look specifically for management/policy/security configuration changes. Then verify SIEM alerts if applicable. | SELF/HYBRID |
| **Alert Email Address** | Monitor → Alerts → Action groups. Inspect notification recipients. | SELF |
| **Diagnostic Logs are not enabled** | Examine Diagnostic settings for each applicable resource. Use Defender/Azure Policy to identify resources missing required diagnostics. | SELF |
| **Other / API key rotation** | Check Key Vault Secrets/Keys → expiration/rotation policy and actual timestamps. Ask the application owner only if key rotation occurs outside Key Vault. | HYBRID |
