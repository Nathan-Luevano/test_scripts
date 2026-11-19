## Control-by-control notes

### 1. Complete Inventory

- Azure PaaS inventory documented in Azure subscriptions, NAC SSP and CM Plan for Prod and Pre-Prod.
- 9/29 ISD inventory review requested. Source snapshots: 26 Prod and 27 Pre-Prod storage accounts; two Cosmos DB accounts per environment.

### 2. Network Architecture

- Architecture, ports and protocols referenced in NAC SSP, SLA/ISA, CM Plan and ICD.
- 9/29 ISD request for updated diagrams. Front Door, Application Gateway, APIM and backend service paths described elsewhere.

### 3. Auditable Events Form

- NAC Auditable Events Form completed in 2023; NAC Audit and Accountability SOP dated 7/23/24.
- ISD Splunk requested annual review on 9/29. Same form request repeated in related logging and monitoring controls.

### 4. Data Flow Diagrams

- Prod and Pre-Prod application descriptions reference data-flow diagrams in NAC SSP.
- 9/29 ISD request for updated diagrams. External agencies, APIs, application processing and data stores are relevant flows.

### 5. Network Segmentation

- 10/16 ISD notes VNets and Network Security Groups used in Prod and Pre-Prod.
- Storage and Cosmos network restrictions described elsewhere. Network routes also include APIM and public ingress.

### 6. Use of GFE for Application Development

- 10/16 ISD requested GFE use for development and maintenance in both environments.
- Substantive application-team GFE reply not visible in scan. Developer workstation control separate from Azure PaaS hosting.

### 7. Change Control Board

- NAC change request CR#202609031423 referenced in September 2026 CCB process.
- App team reports routine change submissions. Production entry provides the specific CR reference.

### 8. Encryption in Transit

- HTTPS enabled for web and Function Apps; Azure minimum TLS set to 1.2 per implementation notes.
- TLS 1.2 minimum does not exclude TLS 1.3. Earlier public site observation reportedly negotiated TLS 1.3; frontend and backend paths differ.

### 9. Encryption at Rest

- 26 Prod and 27 Pre-Prod Storage Accounts, two Cosmos DB accounts per environment; provider-managed encryption at rest.
- 22 of 26 Prod storage accounts reported with additional Infrastructure Encryption, separate from baseline encryption.

### 10. PKI Management

- Storage uses Microsoft-managed encryption keys; Cosmos uses service-managed keys.
- 10/16 ISD request concerned PII-bearing resources and whether customer-managed keys apply. CMK deployment not established in source.

### 11. VM/Server Hardening

- No customer-managed VMs or guest OS for NAC Prod/Pre-Prod Azure PaaS workloads.
- 10/16 ISD identified traditional VM/server hardening as Not Applicable to NAC hosting boundary.

### 12. Cloud Platform Hardening

- Defender for Cloud active; CIS 1.3.0, ASC Default, FedRAMP and NIST Rev. 5 initiative descriptions.
- 10/19 Defender findings: Prod 35 (1 High, 4 Medium, 30 Low); Pre-Prod 37 (1 High, 5 Medium, 31 Low).

### 13. Cloud Service Offerings

- Azure PaaS services include App Service, Functions, Cosmos DB, Storage, APIM, Front Door, Application Gateway and Key Vault.
- Service inventory and authorization boundary referenced in subscription and SSP documentation.

### 14. Firewall/IDS/IPS

- Front Door WAF, Application Gateway WAF, APIM and access restrictions documented as boundary controls.
- Older APIM WAF exception and alternative protections discussed with ISD; architecture and cost considerations recorded.

### 15. Web Application Firewall

- 10/16 ISD identified Front Door and Application Gateway WAF resources and policies.
- APIM protection is a separate architecture consideration. NAC web apps and APIs support external state-agency access.

### 16. Least Privilege for IAM

- Azure/Entra RBAC roles include administrative, support, security reader, monitoring and application-related permissions.
- ISD documented role assignments across Prod and Pre-Prod; application privileges differ from subscription privileges.

### 17. SSO for Cloud Access (P Accounts)

- 10/16 ISD: privileged P accounts use Entra/Azure AD SSO and enterprise eAuthentication for Azure access.
- Cloud administration access distinct from external NAC application users.

### 18. Platform Audit Logging

- NAC Prod and Pre-Prod described as integrated with Splunk for subscription and platform log forwarding.
- 2023 Auditable Events Form annual review request also listed.

### 19. Host Audit Logging

- No customer-managed VM/OS audit agents required in NAC PaaS hosting boundary.
- 10/16 ISD classified host audit logging as Not Applicable; platform and application logging addressed separately.

### 20. Database Audit Logging

- Database-related and Function App logs described as visible through Splunk dashboards.
- Some Pre-Prod wording repeats Production; 2023 Auditable Events Form review request repeated.

### 21. Application Audit Logging

- NAC application and Function App logs described as forwarded to Splunk.
- Application logs distinct from subscription platform logs and database audit events.

### 22. Endpoint Security/AV

- No customer-managed NAC VM endpoints requiring traditional antivirus agent.
- Defender PaaS/cloud security protections documented separately; 10/16 ISD noted N/A for host AV.

### 23. Storage Security

- Prod: 26 Storage Accounts, three with public network access from all networks; others with selected VNet/IP restrictions in the snapshot.
- Pre-Prod: 27 accounts, three all-networks, one public access disabled, others selected networks. Public endpoint access is not anonymous blob access.

### 24. Database Security

- Two Cosmos DB accounts per environment; TLS minimum 1.2, service-managed encryption and selected VNet/IP allowances documented.
- Public-network access enabled for selected sources. Private endpoint support exists in Cosmos, but deployed NAC private endpoints not established.

### 25. Limiting Public Access

- 10/20 ISD listed public-network-enabled App Services, Functions, Cosmos, Storage and other resources; older 'nothing public' statement conflicts.
- NAC web/API access intentionally supports state agencies. APIM, WAF, allowlists and private-link controls discussed.

### 26. Web Application Scanning

- Invicti/Netsparker onboarded; NAC_QueryTool-TEST and NAC_Dashboard-TEST scanned on 10/16/26.
- Two Medium findings reported for each test target.

### 27. Operating System Vulnerability Scanning

- No customer-managed guest operating systems in Prod or Pre-Prod.
- 10/19 ISD described traditional OS vulnerability scans as Not Applicable; PaaS scanning through other tools.

### 28. Container Scanning

- Application descriptions state no containers used in NAC Prod or Pre-Prod.
- 10/19 ISD marked container scanning Not Applicable for documented hosting scope.

### 29. Cloud Platform Security Scanning

- Defender for Cloud enabled for NAC Prod and Pre-Prod; baseline configuration assessment documented.
- 10/19 findings: 35 Prod and 37 Pre-Prod cloud configuration weaknesses.

### 30. Static Application Security Testing

- SonarQube scans NAC source on every commit, per app response; CI/CD-linked SAST described.
- Cited 6/18/26 SonarQube scan reported zero vulnerabilities and zero Security Hotspots.

### 31. Code Repository

- FNA/USDA GitHub identified in reviewer feedback as NAC source repository platform.
- 10/19 ISD repository question; Dom and JP identified as internal contacts in review notes.

### 32. Security Information Event Monitoring

- NAC Prod and Pre-Prod integrated with Splunk for centralized monitoring.
- 2023 Auditable Events Form review requested again in this row.

### 33. DevSecOps Tools

- FNA GitHub, SonarQube, Invicti and CI/CD automation documented across NAC review.
- 10/19 ISD requested list of development/maintenance/deployment security tools; pipeline orchestrator not named in scan.

### 34. Multi-Factor Authentication

- 10/16 ISD: Azure P-account access through Entra SSO and enterprise eAuthentication.
- ICAM/eAuth phishing-resistant MFA applies to covered users; external application users are a separate population.

### 35. Password Policy

- Enterprise Entra/AD and eAuthentication integration documented for Azure sign-in.
- App description repeats SSO authentication statement; specific password parameters not supplied in this row.

### 36. PII Storage and Protection (if applicable)

- PII protection and encryption described; Storage and Cosmos use provider/service-managed keys.
- ISD requested PII-bearing resource identification and customer-managed-key applicability.

### 37. Federated Identity (if applicable)

- Entra/Azure AD single sign-on with enterprise eAuthentication documented for Azure privileged access.
- External state-agency application identity arrangements not described by P-account evidence.

### 38. Device Posture-Based Access

- No NAC-hosted client devices or VMs; 10/19 ISD classified as Not Applicable in hosting boundary.
- Does not separately establish client-device compliance checks for users accessing NAC.

### 39. Software Asset Inventory Automation and Reconciliation

- Azure PaaS resources inventoried through subscriptions/SSP and CM Plan.
- 10/19 ISD linked traditional Tanium software discovery to managed hosts; no NAC guest VMs.

### 40. Threat Hunting

- Application narrative places threat-hunting tooling and testing with ISD rather than NAC team.
- NAC telemetry connected to Splunk; 2023 Auditable Events Form request repeated.

### 41. SDLC Security Capabilities

- SonarQube source analysis on every commit; automated CI/CD and recurring Invicti DAST.
- App notes Invicti cadence: Dev daily, Test weekly, Pre-Prod monthly.

### 42. Vulnerability Management

- Invicti 10/16/26: two Medium findings each for NAC_QueryTool-TEST and NAC_Dashboard-TEST; 6/18/26 SonarQube: zero vulnerabilities/hotspots.
- Defender 10/19/26: Prod 35 (1 High, 4 Medium, 30 Low); Pre-Prod 37 (1 High, 5 Medium, 31 Low). No NAC PaaS Nessus/STIG host scans.

### 43. Attribute Visibility/Analytics

- Azure diagnostic/subscription analytics and Splunk forwarding described.
- NAC EA Crosswalk referenced nearby; 2023 Auditable Events Form review repeated.

### 44. Identity Risk Profile

- NAC EA Crosswalk completed; IAL, AAL and FAL determined/evaluated.
- Enterprise P-account access and eAuthentication documented; assurance levels distinct from dynamic identity risk scoring.

### 45. Automated Access Revocation

- App notes no deprecated accounts currently on system; project team manages NAC membership.
- OIT handles access removal for departed members. Automated revocation mechanism not directly detailed.

### 46. Database Backup

- Two Azure Cosmos DB accounts identified in each environment.
- 10/19 ISD requested database backup details; mode, retention and restoration not described in scanned response.

### 47. Log Alerts for Policy Changes

- Splunk and Azure monitoring established in related controls.
- 2023 Auditable Events Form review repeated; specific policy-change alert configuration not described in this row.

### 48. Alert Email Address

- 10/19 ISD requested NAC security alert POCs for Prod and Pre-Prod.
- Reviewer identified Hunter and Celeste for Splunk distribution-list information; recipient addresses not present in scan.

### 49. Diagnostic Logs are not enabled

- Historical checklist item title is negative; other rows describe Azure diagnostics and Splunk log forwarding.
- Individual App Service/Function/APIM/Cosmos/Storage diagnostic category configuration not enumerated.

### 50. Other: API Key Rotation and ISA

- NAC team accepted proposed two-year API key rotation; existing ISA Part II still described as requiring annual rotation.
- 10/19 ISD asked if two-year interval and ISA update had been implemented; Mike Chapman identified as RMF POC.
