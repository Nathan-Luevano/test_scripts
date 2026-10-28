Yes. With the meeting context, I would rebuild the working draft around Mike's approach:

**Use the best-fit maturity level, count enterprise and hosting-provider inherited controls when they actually apply, do not penalize an application because the capability is provided by Azure or DISC PaaS, and explain what prevents the next level when there is a meaningful ceiling.**

For STARS specifically, I would treat DISC PaaS capabilities as inherited capabilities even though we cannot directly inspect the underlying infrastructure. For NAC, I would treat Azure PaaS, Defender, Entra, platform guardrails, and infrastructure-as-code as part of the capability. I would still avoid assuming a provider does something when we have zero basis for it.

Below is the version I would actually put into the workbook now.

# NAC

### Overall context note

> NAC is primarily hosted on Azure PaaS and inherits significant security capabilities from Azure and USDA enterprise services. Where conventional server, endpoint, or infrastructure controls are abstracted by PaaS, maturity is assessed against the controls applicable to the resources NAC actually manages rather than against controls that cannot meaningfully be implemented by the application team.

## Identity

| Function | Highlight | NAC rationale / notes |
|---|---|---|
| **Authentication** | **Initial** | NAC uses enterprise-managed Azure/Entra SSO and stronger authentication for applicable internal users. The rating is constrained by the broader applicable user population because phishing-resistant MFA has not been confirmed for every user population that may access NAC. Advanced would require phishing-resistant MFA to apply consistently to all applicable users. |
| **Identity Stores** | **Optimal** | NAC relies primarily on enterprise-managed identity services rather than maintaining an independent application credential store. Identity services are integrated through the enterprise Azure/Entra architecture. This is the highest practical capability for the application unless an unmanaged local identity store is later identified. |
| **Risk Assessments** | **Advanced** | Enterprise identity and access services provide automated risk and contextual information that can inform access decisions. This supports Advanced. Continuous real-time identity-risk evaluation for all applicable NAC populations has not been demonstrated, so Optimal is not supported. |
| **Access Management** | **Advanced** | NAC uses structured roles, least-privilege access, enterprise identity, and controlled access requests. Access is centrally enforced rather than being purely application-local. Comprehensive just-in-time and just-enough authorization tailored continuously to individual resource actions has not been demonstrated. |
| **Visibility and Analytics** | **Advanced** | Authentication, access, Azure platform, and security telemetry are available through enterprise logging and Splunk/Azure monitoring. Automated alerting and analysis are present. Full behavioral analytics and comprehensive enterprise-wide correlation for every applicable identity source have not been confirmed. |
| **Automation and Orchestration** | **Advanced** | NAC inherits automated identity-policy enforcement and portions of identity lifecycle handling from enterprise Entra/Azure services. Automation exists, but the full lifecycle is not demonstrated as completely automated for privileged access, provisioning, deprovisioning, and risk-driven access changes. |
| **Governance** | **Advanced** | NAC is governed through enterprise IAM requirements, application access controls, security requirements, and recurring review processes. Enforcement includes automation, but continuous dynamically updated governance across the entire identity lifecycle has not been demonstrated. |

## Devices

| Function | Highlight | NAC rationale / notes |
|---|---|---|
| **Policy Enforcement & Compliance Monitoring** | **Optimal** | NAC is PaaS-based and relies on Azure platform controls, infrastructure-as-code, Defender, and cloud configuration guardrails rather than conventional endpoint configuration. Applicable resource policies can therefore be enforced consistently and centrally across the resources within NAC's control. There is little additional conventional device-level enforcement the application team could implement. |
| **Asset & Supply Chain Risk Management** | **Initial** | Azure provides strong resource inventory and the enterprise has software approval, change-management, baseline, and vulnerability-management processes. However, automated end-to-end supply-chain risk assessment across vendors, acquisitions, development cycles, and third parties has not been demonstrated. |
| **Resource Access** | **Optimal** | NAC's PaaS architecture removes much of the conventional device-access layer. Applicable Azure resources are governed through platform identity, private connectivity, resource controls, and enterprise access mechanisms. For the in-scope PaaS resources, this appears to represent the practical maximum device/resource-access capability. |
| **Device Threat Protection** | **Optimal** | NAC benefits from Azure Defender and platform-native protections applied to the PaaS resources it actually uses. Because NAC does not operate a conventional server or endpoint fleet, traditional endpoint agents are largely not applicable. Platform-managed threat protection represents the highest meaningful implementation for the current architecture. |
| **Visibility and Analytics** | **Advanced** | Azure inventory, Defender, Azure logging, and Splunk provide centralized visibility into NAC virtual/cloud assets and their security posture. Advanced is the best fit because visibility is strongly automated, but comprehensive anomaly analysis of provisioning/deprovisioning patterns has not been confirmed. |
| **Automation and Orchestration** | **Advanced** | NAC uses PaaS resources and cloud automation rather than conventional endpoint orchestration. Azure and infrastructure-as-code provide automated provisioning/configuration and platform enforcement. Full automated remediation and lifecycle orchestration based on detected device/resource risk have not been demonstrated. |
| **Governance** | **Advanced** | NAC is governed through USDA enterprise policies, Azure/cloud security requirements, FedRAMP Moderate requirements, NIST requirements, platform controls, and automated or partially automated enforcement. Optimal is not supported because identified configuration issues are not necessarily automatically corrected. |

## Networks

| Function | Highlight | NAC rationale / notes |
|---|---|---|
| **Network Segmentation** | **Advanced** | NAC uses Azure VNets/subnets, NSGs, private endpoints/private links, APIM/application gateway controls, and WAF protections to isolate application components and limit service connectivity. This is substantially beyond a large perimeter model. Dynamic just-in-time network interconnections and extensive user/application micro-segmentation have not been demonstrated, so Optimal is not supported. |
| **Network Traffic Management** | **Initial** | NAC uses defined Azure routing, NSG, application gateway/APIM, and other service-specific traffic controls. These controls map traffic to known application paths, but the evidence does not show dynamic risk-aware network rule optimization. |
| **Traffic Encryption** | **Advanced** | Applicable NAC application traffic is configured for HTTPS/TLS, with Azure-managed cryptographic capabilities and centralized platform key management. Encryption is broadly implemented across applicable cloud resources. Continuous cryptographic agility and enterprise-wide automatic rotation to the latest standards have not been demonstrated. |
| **Network Resilience** | **Advanced** | NAC inherits availability and resiliency capabilities from Azure PaaS rather than relying solely on application-managed servers. The managed platform can provide resilience across the application's applicable services. Optimal is not supported because holistic dynamic adaptation to changing availability demands across all workloads has not been demonstrated. |
| **Visibility and Analytics** | **Advanced** | Azure monitoring, Defender, diagnostic logging, WAF/platform telemetry, and Splunk provide centralized network and security visibility. Multiple telemetry sources can be correlated for security monitoring. Full enterprise-wide automated correlation across every network detection source has not been demonstrated. |
| **Automation and Orchestration** | **Advanced** | NAC benefits from Azure automation and infrastructure-as-code for resource/network configuration and lifecycle management. This supports automated change management beyond manual networking. Optimal would require essentially all applicable networking to be managed as code with automated initiation and expiration tied dynamically to changing needs, which has not been fully established. |
| **Governance** | **Advanced** | NAC inherits enterprise network requirements while implementing application-specific Azure network protections. Enterprise policies and tailored local controls coexist, which aligns well with Advanced. Dynamic external connectivity based on user/application workflows has not been demonstrated. |

## Applications / Workloads

| Function | Highlight | NAC rationale / notes |
|---|---|---|
| **Application Access** | **Advanced** | NAC application access is integrated with enterprise identity/SSO, role-based authorization, and centrally enforced access controls rather than relying only on local application credentials. Contextual enterprise controls support automated authorization. Continuous authorization using real-time behavioral risk has not been demonstrated. |
| **Application Threat Protections** | **Advanced** | NAC uses layered threat protection including Defender for Cloud, WAF, SonarQube, Invicti, and enterprise monitoring. Protections are integrated into application and cloud workflows rather than being limited to generic perimeter controls. Real-time content-aware protection tailored to sophisticated attacks across every application workflow has not been established. |
| **Accessible Applications** | **Advanced** | NAC application services can be made available to authorized users through controlled Azure application endpoints while backend resources remain protected through private networking and access controls. This aligns with making applicable applications available securely rather than exposing underlying resources directly. |
| **Secure Application Development & Deployment Workflow** | **Advanced** | NAC uses structured development/test/pre-production/production processes and CI/CD-based deployment with security tooling integrated into development. This is beyond ad hoc deployment. Evidence does not yet establish fully immutable workloads with all administrative deployment access removed, so Optimal is not supported. |
| **Application Security Testing** | **Optimal** | SonarQube performs source-code analysis on every commit and Invicti performs recurring DAST across environments, with the checklist documenting automated SAST/DAST integration with CI/CD. For NAC, routine automated security testing throughout the development lifecycle is strongly supported and is the best fit for Optimal. |
| **Visibility and Analytics** | **Advanced** | NAC application, platform, security, and diagnostic telemetry is centrally available through Azure and Splunk, providing automated monitoring and analysis across the application environment. Continuous enterprise-wide dynamic monitoring across every application and dependency has not been established. |
| **Automation and Orchestration** | **Advanced** | NAC uses CI/CD and cloud automation to manage application deployment and security testing, with Azure providing additional platform automation. Automated configuration exists, but continuous risk-driven optimization of security and performance has not been demonstrated. |
| **Governance** | **Advanced** | NAC application development and deployment are governed by enterprise policies, security engineering requirements, change management, security testing, and automated development tooling. Optimal would require policy enforcement to be fully automated and dynamically updated throughout CI/CD, which is not yet established. |

## Data

| Function | Highlight | NAC rationale / notes |
|---|---|---|
| **Data Inventory Management** | **Initial** | NAC data resources are inventoried through Azure and Defender, providing automated visibility into the cloud resources that store/process data. However, this does not yet demonstrate enterprise-wide automated discovery of all data objects coupled with DLP based on labels or attributes. |
| **Data Categorization** | **Initial** | NAC has defined security/privacy requirements and identified protected data, but automated tiered data categorization and labeling across the application have not been demonstrated. Initial is the best fit pending evidence of automated classification. |
| **Data Availability** | **Advanced** | NAC relies on Azure-managed data services and PaaS availability capabilities rather than standalone on-premises data stores. Platform redundancy and managed recovery capabilities support a highly available architecture. Dynamic user/entity-specific optimization of historical data availability has not been demonstrated. |
| **Data Access** | **Initial** | Data access is centrally controlled through enterprise identity, Azure permissions, application authorization, private connectivity, and least privilege. Automated least-privilege controls are present, but access decisions based jointly on identity risk, device risk, application, data category, and time-bound conditions have not been demonstrated. |
| **Data Encryption** | **Advanced** | Applicable NAC storage/databases are encrypted at rest and application traffic is encrypted in transit, with Azure-managed keys providing centralized key-management capability. Encryption in use and broader cryptographic-agility capabilities required for Optimal have not been demonstrated. |
| **Visibility and Analytics** | **Advanced** | Azure/Defender/Splunk provide visibility into applicable data resources, security configurations, access-related logs, and platform activity. Automated analysis exists, but full data-lifecycle visibility with predictive analytics has not been demonstrated. |
| **Automation and Orchestration** | **Advanced** | Azure PaaS provides automated encryption, platform security monitoring, backup/recovery functions, and policy enforcement for applicable data resources. Automated data classification and dynamic risk-driven data-access remediation are not yet demonstrated, preventing Optimal. |
| **Governance** | **Advanced** | NAC data controls are governed by enterprise security/privacy requirements, Azure policies, access controls, encryption requirements, and security engineering oversight. The governance model is mature and partially automated, but not shown to be dynamically and continuously enforced across every data lifecycle function. |

---

# STARS

### Overall context note

> STARS operates within DISC PaaS/enterprise hosting and inherits substantial infrastructure, endpoint, networking, identity, logging, patching, and security capabilities from the hosting provider and USDA enterprise services. The application team may not directly operate or have visibility into those underlying controls. Where the provider performs the capability for STARS, that inherited capability is included in the maturity assessment.

That sentence is important. I would put something similar somewhere prominent so nobody interprets missing application-team access as absence of the control.

## Identity

| Function | Highlight | STARS rationale / notes |
|---|---|---|
| **Authentication** | **Initial** | STARS uses enterprise identity services including EAD, USDA eAuthentication, ICAM, and PIV/LincPass for applicable users. Internal authentication is strong, but STARS also has externally accessible components and external/non-USDA populations. Phishing-resistant MFA has not been confirmed for every applicable user population, which constrains the best-fit rating to Initial. |
| **Identity Stores** | **Optimal** | Human authentication is primarily provided through enterprise-managed EAD/eAuthentication/ICAM rather than an independent STARS username/password identity store. Application roles remain within STARS, but that is authorization rather than necessarily a separate authentication identity store. Optimal is the best guess provided Linux/SQL/service identities are provider-managed or appropriately integrated. |
| **Risk Assessments** | **Advanced** | STARS inherits enterprise identity assurance and risk capabilities and has documented IAL2/AAL2 requirements. Automated enterprise mechanisms can inform access decisions. Real-time continuous identity-risk analysis across all internal and external STARS users has not been demonstrated. |
| **Access Management** | **Advanced** | STARS uses enterprise authentication, role-based access controls, formal access requests, least privilege, and restricted privileged/database access. Structured need-based access exists, but comprehensive JIT/JEA authorization tailored continuously to individual resource actions has not been demonstrated. |
| **Visibility and Analytics** | **Advanced** | Identity, authentication, application, and security events are available through enterprise logging and Splunk, with recurring review of unusual activity. Automated analysis exists at the enterprise level, but comprehensive behavior-based analytics across every STARS identity population have not been confirmed. |
| **Automation and Orchestration** | **Advanced** | STARS inherits automated account and identity lifecycle capabilities through ICAM/EAD, including integration with USDA personnel processes. Account disablement can be triggered through enterprise lifecycle processes. Full automation of privileged identities and all application-specific roles across the complete lifecycle has not been established. |
| **Governance** | **Advanced** | STARS identity governance is supported by ICAM, the Access Control SOP, identity-assurance documentation, role definitions, approval processes, and enterprise policy. Governance is well established but not demonstrated as fully automated and dynamically updated across all identities. |

## Devices

| Function | Highlight | STARS rationale / notes |
|---|---|---|
| **Policy Enforcement & Compliance Monitoring** | **Advanced** | STARS inherits enterprise and DISC hosting controls for server baselines, vulnerability scanning, patching, endpoint protection, and configuration management. Some enforcement is automated and centrally managed. Manual patching for portions of the environment prevents treating the capability as fully automated/Optimal. |
| **Asset & Supply Chain Risk Management** | **Initial** | STARS has documented hardware/software inventories, enterprise software-approval processes, vulnerability management, lifecycle monitoring, and change control. However, automated multi-vendor supply-chain risk assessment, acquisition verification, and third-party lifecycle analytics have not been demonstrated. |
| **Resource Access** | **Advanced** | STARS relies on enterprise network, identity, VPN/remote access, and hosting-provider controls to regulate access to hosted resources. Device/resource controls are inherited from the enterprise and DISC environment. Evidence is sufficient for Advanced, but real-time device-risk analytics driving access decisions have not been demonstrated. |
| **Device Threat Protection** | **Advanced** | STARS inherits enterprise endpoint and vulnerability-management capabilities including Tanium, Microsoft Defender/antimalware, Tenable/Nessus, centralized patching, and secure baselines. These provide integrated protection across the hosted environment. Optimal is not supported because complete coverage and automated threat-response/isolation across every applicable host have not been confirmed. |
| **Visibility and Analytics** | **Advanced** | STARS benefits from Tenable/Nessus, Tanium, Splunk, host/system logging, and DISC/enterprise infrastructure monitoring. Although FNA may not directly see all underlying provider telemetry, the hosting environment performs much of the applicable monitoring. Comprehensive automated anomaly analysis across every provider-managed asset has not been confirmed. |
| **Automation and Orchestration** | **Advanced** | STARS is hosted in DISC PaaS and inherits automated infrastructure-management capabilities that the application team cannot directly perform. Centralized patching, scanning, protection, and provider-managed operations demonstrate meaningful automation. Full automated isolation/remediation of noncompliant assets has not been confirmed, so Advanced is the best fit. |
| **Governance** | **Advanced** | STARS is governed through USDA enterprise policies, DISC hosting requirements, formal virtual/server build processes, security baselines, scanning/monitoring, change control, and partially automated enforcement. Optimal is not supported because portions of infrastructure management and remediation remain manual or provider-dependent. |

## Networks

| Function | Highlight | STARS rationale / notes |
|---|---|---|
| **Network Segmentation** | **Initial** | STARS uses a three-tier architecture, DMZ separation, enterprise firewalls, IDS/IPS, and internal network boundaries. These provide meaningful workload isolation and service-specific connectivity, but the evidence describes primarily traditional/static segmentation rather than distributed micro-perimeters. |
| **Network Traffic Management** | **Initial** | Traffic is controlled using enterprise firewall rules, IDS/IPS, defined ports/protocols, web filtering, DMZ boundaries, and provider-managed network services. The controls are mature but appear primarily static rather than dynamically adjusted based on automated risk assessments. |
| **Traffic Encryption** | **Initial** | STARS uses HTTPS/TLS, SQL connection encryption, IPsec, PKI, AES, and other enterprise cryptographic controls. However, Encryption in Transit was only partially implemented in the checklist and internal AJP traffic was identified, so Advanced cannot be supported without confirming full encryption of all applicable traffic. |
| **Network Resilience** | **Advanced** | DISC hosting, disaster-recovery capabilities, clustered application/web servers, backups, and provider-managed infrastructure provide substantial resilience beyond individual manually configured workloads. Given the inherited PaaS environment, Advanced is the best fit even though dynamic resilience mechanisms are not directly visible to the application team. |
| **Visibility and Analytics** | **Advanced** | STARS inherits enterprise firewall/IDS monitoring, DISC infrastructure monitoring, Splunk, and application/server telemetry. Multiple sources support centralized situational awareness. Full automated correlation across all hosting-provider network telemetry is not directly verified, so Optimal is not selected. |
| **Automation and Orchestration** | **Advanced** | DISC PaaS manages much of the underlying network lifecycle and configuration outside the application team's direct control. Provider-managed automation should be credited as an inherited capability. Advanced is the best fit, while fully infrastructure-as-code, dynamically initiated/expired connectivity has not been confirmed. |
| **Governance** | **Advanced** | STARS inherits USDA/DISC enterprise network policies and implements application-specific DMZ, firewall, and architecture controls. This aligns with enterprise-wide policies tailored to individual network protections. Dynamic workflow-driven external connections have not been established. |

## Applications / Workloads

| Function | Highlight | STARS rationale / notes |
|---|---|---|
| **Application Access** | **Advanced** | STARS uses enterprise EAD/eAuthentication/PIV plus application role-based authorization and formal access processes. Enterprise identity and application authorization provide automated access enforcement beyond purely static local credentials. Continuous real-time risk-based authorization has not been demonstrated. |
| **Application Threat Protections** | **Advanced** | STARS uses enterprise firewalls, IDS/IPS, security monitoring, SonarQube, Invicti, Nessus/Tenable, endpoint protections, and provider-managed infrastructure security. These provide layered protection across application workflows. Optimal is not supported because real-time content-aware protections against sophisticated application-specific attacks have not been demonstrated across all workflows. |
| **Accessible Applications** | **Advanced** | STARS includes public-facing OSA/ORA components hosted through protected DMZ/network boundaries while internal services remain restricted. Applicable applications are made available to authorized external users where required rather than exposing the full environment. This aligns best with Advanced. |
| **Secure Application Development & Deployment Workflow** | **Initial** | STARS has an established Agile SDLC, QA/UAT/staging, formal change management, Jira/Remedy/TFS, and separated environments. However, Legacy STARS evidence does not show fully automated deployment or removal of developer/admin access from production deployment workflows. |
| **Application Security Testing** | **Advanced** | STARS uses SonarQube, Invicti, and Tenable/Nessus for application/security testing, with recurring automated scanning. This supports integration of security testing into the development/operational process. Optimal is not supported because consistent CI/CD gating and automated testing throughout every Legacy STARS release have not been confirmed. |
| **Visibility and Analytics** | **Advanced** | STARS uses application/server logging, Tomcat logging, Splunk, security monitoring, and provider-managed telemetry to monitor application activity and identify unusual events. Broad automated visibility exists, but continuous dynamic enterprise-wide application analytics across all dependencies have not been established. |
| **Automation and Orchestration** | **Advanced** | STARS inherits provider automation through DISC PaaS and uses recurring automated security scanning and enterprise monitoring. Although the application team does not directly orchestrate the underlying platform, those inherited controls apply to STARS. Continuous automated application reconfiguration based on operational/risk conditions has not been demonstrated. |
| **Governance** | **Advanced** | STARS has substantial governance through the SSP, Agile SDLC, CMP, Access Control SOP, Audit and Accountability SOP, ISCM Plan, CCB, enterprise hosting requirements, and security-testing processes. Some workflow automation exists, but application governance is not fully automated through CI/CD. |

## Data

| Function | Highlight | STARS rationale / notes |
|---|---|---|
| **Data Inventory Management** | **Initial** | STARS documents its data stores and sensitive information through the SSP, PIA, architecture documentation, SQL/database documentation, and enterprise inventory processes. DISC hosting provides additional infrastructure-level inventory. Automated discovery of all data objects coupled to DLP has not been demonstrated. |
| **Data Categorization** | **Initial** | The PIA clearly identifies categories of sensitive data, including PII and financial/business information, and associated handling requirements. This is more structured than ad hoc categorization, but automated tiered labeling/classification has not been demonstrated. |
| **Data Availability** | **Advanced** | STARS benefits from DISC hosting, database/system backup schedules, offsite backup capability, documented RPO/RTO, disaster recovery, and clustered/redundant application components. These support highly available data services. Dynamic availability optimized to individual user/entity needs has not been demonstrated. |
| **Data Access** | **Initial** | STARS uses enterprise authentication, RBAC, least privilege, restricted SQL access, and formal approval processes to control data access. These provide strong automated/structured least-privilege controls, but contextual decisions incorporating identity risk, device risk, application, data category, and time limits are not demonstrated. |
| **Data Encryption** | **Initial** | STARS documentation states PII/SQL data is encrypted and identifies HTTPS/TLS, SQL connection encryption, IPsec, PKI, and AES. However, the checklist contains conflicting Encryption at Rest and Encryption in Transit statuses, so Advanced should not be selected until the exact coverage is reconciled. |
| **Visibility and Analytics** | **Initial** | STARS logs application, system, and database activity and forwards significant telemetry to Splunk, but the checklist explicitly indicates that not all database events are centrally forwarded or reviewed. This prevents treating data visibility as comprehensive enterprise-wide analytics. |
| **Automation and Orchestration** | **Advanced** | STARS inherits automated backup, hosting, infrastructure protection, recurring scanning, logging, and provider-managed data-platform capabilities through DISC and enterprise services. Dynamic data classification, DLP remediation, or risk-driven data-access orchestration have not been demonstrated, preventing Optimal. |
| **Governance** | **Advanced** | STARS data governance is supported through the PIA, SSP, Access Control SOP, Audit and Accountability SOP, backup/recovery requirements, least privilege, and USDA/DISC enterprise security requirements. Governance is comprehensive but not shown to be continuously and dynamically automated. |

## What I would put in front of Mike first

The overall pattern is now much more consistent with the meeting:

| Pillar | NAC pattern | STARS pattern |
|---|---|---|
| **Identity** | Mostly **Advanced**, with Authentication at **Initial** and Identity Stores at **Optimal** | Mostly **Advanced**, with Authentication at **Initial** and Identity Stores provisionally **Optimal** |
| **Devices** | Mostly **Advanced/Optimal** because Azure PaaS is the applicable control plane | Mostly **Advanced**, with Supply Chain at **Initial** |
| **Networks** | Mostly **Advanced** | **Initial** for static segmentation/traffic/encryption, **Advanced** for inherited resilience/visibility/automation/governance |
| **Applications** | Mostly **Advanced**, Application Security Testing **Optimal** | Mostly **Advanced**, Secure Development Workflow **Initial** |
| **Data** | Mostly **Advanced**, inventory/categorization/access lower | Mixed **Initial/Advanced**, primarily because classification, access context, encryption evidence, and centralized database visibility are less complete |

The thing I would tell Mike is:

> **“I redid the ratings using the enterprise-aware best-fit approach from our meeting. I am counting Azure, ICAM, DISC PaaS, Splunk, Tanium, and other inherited services when they actually provide the capability to the application. I am also not automatically dropping an application because the app team cannot see or operate an inherited control. The rationale explains why the selected level is the best fit and, where it matters, what prevents the next level.”**

That is now much closer to the assessment method Mike was describing than our original application-only approach.
