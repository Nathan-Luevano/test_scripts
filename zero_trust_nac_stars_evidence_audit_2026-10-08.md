# NAC and STARS: CISA Zero Trust Maturity Assessment

> **Identity pillar | Working draft for Mike | Updated October 8, 2026**

## Scope and assessment approach

> **Architecture correction, October 8, 2026:** **STARS is hosted on FNA AVS, not DISC PaaS.** NAC remains Azure PaaS. Treat FNA AVS as the current STARS hosting environment for all five pillars. The STARS checklist includes references to DISC/CEC patching, backups, network services and a statement that STARS was fully hosted at DISC. Such statements may describe historical architecture or separately inherited services. **Do not use them to establish the current STARS hosting location or assumed control ownership.** Confirm which common controls actually protect STARS on FNA AVS before granting maturity credit.

This file has been assembled one pillar at a time. **All five pillars are now available for discussion: Identity, Devices, Networks, Applications/Workloads and Data.**

These are enterprise-aware **preliminary best-fit** ratings. Documented USDA/ICAM, CEC/eAuthentication, Azure and other inherited controls count where applicable. A product's capability or enterprise ownership alone does not establish that the exact CISA maturity characteristic is enforced.

- **Excel-ready note:** Descriptive text for the maturity/notes column. It states implemented or reported controls without using phrases such as "I chose this level because."
- **Checklist excerpt:** Direct checklist language wherever available, distinguished from team clarifications and policy requirements.
- **Explanation:** The exact CISA capability being evaluated and the distinction between documented evidence and outstanding confirmation.
- **Provisional:** The proposed maturity level is a meeting baseline and needs confirmation of at least one defining characteristic before final sign-off.

**Framework:** [CISA Zero Trust Maturity Model v2](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf), Identity pillar (Table 2).

## Identity maturity summary

| Function | NAC maturity | STARS maturity |
|---|---|---|
| Authentication | **Advanced (provisional)** | **Advanced (provisional)** |
| Identity Stores | **Optimal (provisional)** | **Advanced (provisional)** |
| Risk Assessments | **Advanced (provisional)** | **Advanced (provisional)** |
| Access Management | **Advanced (provisional)** | **Advanced (provisional)** |
| Visibility and Analytics Capability | **Advanced** | **Advanced (provisional)** |
| Automation and Orchestration Capability | **Advanced (provisional)** | **Advanced (provisional)** |
| Governance Capability | **Advanced (provisional)** | **Advanced (provisional)** |

---

## Identity pillar: detailed notes

### 1. Authentication

**What CISA requires:** Advanced requires phishing-resistant multifactor authentication for all applicable identities. Optimal adds continuous identity validation, rather than validating identity only at initial access.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC uses ICAM/eAuthentication SSO with PIV for Azure access; PIV is phishing-resistant MFA, aligning with CISA Advanced authentication. Confirm whether the requirement covers every applicable user and exception. Optimal would additionally require continuous identity validation.

**Checklist evidence:** **SSO for Cloud Access:** “All access to Azure NAC environment is through SSO using PIV cards.”

**Manager walkthrough:** Advanced is the working level because the checklist states all NAC Azure access uses PIV-based SSO and the team confirms ICAM/eAuthentication's phishing-resistant MFA. Verify any external, non-PIV or service identity exceptions before treating the all-identities criterion as confirmed.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses enterprise ICAM/eAuthentication and PIV/LincPass phishing-resistant MFA, supporting an Advanced working level. The checklist also describes a username/password path for users awaiting LincPass; confirm whether that exception remains active and whether all applicable users are covered. Optimal continuous identity validation is not demonstrated.

**Checklist evidence:** **Cloud Platform Hardening:** “Identification and authentication for STARS is implemented by the USDA Client Experience Center (CEC) Enterprise Active Directory (EAD).”

**Manager walkthrough:** Advanced is the working level because ICAM/eAuthentication supports phishing-resistant MFA and STARS uses PIV/LincPass for applicable users. The checklist also describes a username/password exception for users awaiting LincPass, so confirm whether it remains active and whether every applicable identity is protected.

**Question for the team:** Can ICAM confirm whether every applicable NAC and STARS user is required to use phishing-resistant MFA, or whether some populations can authenticate through other mechanisms?

---

### 2. Identity Stores

**What CISA requires:** Advanced calls for secure consolidation and integration of self-managed and hosted identity stores. Optimal calls for appropriate integration of identity stores across partners and environments.

#### NAC | **<u>OPTIMAL</u>** (provisional)

**Excel-ready note**

> **OPTIMAL**
>
> NAC federates authentication through Azure AD and CEC/eAuthentication rather than a documented local human-password store, supporting an integrated identity model. Optimal is provisional until local database, administrative and service identities, and cross-environment store integration, are verified.

**Checklist evidence:** **SSO for Cloud Access:** “Fully inherited from Azure AAD as well as CEC/eAuth.”

**Manager walkthrough:** The evidence documents enterprise integration and does not identify a separate NAC human credential store. That supports a high best-fit level in the NAC architecture. The Optimal placement is provisional: serverless hosting alone is not proof that database, service, local and partner identity stores are all appropriately integrated.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS integrates enterprise EAD/eAuthentication/ICAM with application authorization roles stored in FNS Common DB. This supports the Advanced identity-store integration model. Verify local SQL, Linux and service identities before claiming Optimal integration across all environments.

**Checklist evidence:** **Cloud Platform Hardening:** “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

**Manager walkthrough:** STARS separates enterprise human authentication from application authorization data in FNS Common DB. This supports integration rather than a purely local identity architecture. We retain Advanced while checking whether local OS, SQL and service identity stores fall outside enterprise lifecycle management.

**Question for the team:** Does STARS use SQL Server authentication with database-local usernames/passwords, or are database connections authenticated through centrally managed enterprise identities? For NAC, can we verify managed identities and local application credentials in Azure?

---

### 3. Risk Assessments

**What CISA requires:** Advanced uses some automated identity-risk analysis and dynamic rules to inform access decisions and response. Optimal requires continuous, real-time identity-risk analysis and dynamic protection.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC's enterprise identity-assurance crosswalk evaluates IAL, AAL and FAL, and ICAM centrally manages authentication, supporting an Advanced working risk-assessment program. Confirm that automated user/sign-in risk signals dynamically change access decisions; assurance-level documentation alone does not prove that behavior.

**Checklist evidence:** **Identity Risk Profile:** “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

**Manager walkthrough:** The crosswalk and enterprise IAM controls demonstrate formal identity assurance. The CISO VPN annotation adds an automated enterprise access control for the FNA population. But identity assurance and automated network access do not in themselves establish automated risk scoring; we need the ICAM mechanism and examples of dynamic enforcement.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS documents IAL2/AAL2 identity assurance and inherits ICAM controls. These provide a centrally governed risk-assessment foundation for provisional Advanced; verify automated identity-risk analysis and dynamic access decisions before treating the defining requirement as confirmed.

**Checklist evidence:** **Security Information Event Monitoring, Notes from ISD:** “Inherited by ICAM.”

**Manager walkthrough:** IAL2/AAL2 and inherited ICAM show defined identity assurance requirements. Advanced identity risk is a separate CISA behavior involving automated and dynamic risk-based decisions. This remains a working Advanced placement until ICAM confirms that behavior.

**Question for the team:** Does ICAM actually perform automated identity-risk assessment, such as suspicious sign-in detection, risk-based access denial, or authentication escalation?

---

### 4. Access Management

**What CISA requires:** Advanced includes need-based and session-based authorization tailored to privileged users' actions and resources. Optimal automates just-in-time and just-enough access.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC uses enterprise SSO and documented application access controls, supporting centralized authorization and a provisional Advanced level. Verify whether privileges are need-based, scoped to sessions/resources and automatically expire; CCB approvals alone do not establish session authorization.

**Checklist evidence:** **Least Privilege for IAM:** “NAC application access will be tested as part of the assessment AC controls.”

**Manager walkthrough:** Enterprise SSO and formal changes help support access governance, but do not prove session-scoped authorization. The NAC checklist says access will be tested under AC controls. CCB requirements address change oversight, which is related but not interchangeable with the CISA Advanced access-management condition.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses role-based authorization in FNS Common DB and limits privileged SQL access through approved DBA/support accounts. This supports structured need-based access and provisional Advanced. Confirm session-specific and time-limited privileges; Optimal would add automated JIT/JEA authorization.

**Checklist evidence:** **Cloud Platform Hardening:** “Only Database Administrators (DBAs) and support personnel can have an account on the SQL Server.”

**Manager walkthrough:** The FNS Common DB role mechanism and DBA account restriction establish controlled authorization. FNS-574 is direct evidence of formal privileged approval, but not of temporary or session-based privileges. The team should show a representative privileged-access request and its expiration.

**Question for the team:** Are privileged NAC and STARS access rights time-limited or tied to an approved session? Does the CCB process apply only to application changes, or also to changes in user access permissions?

---

### 5. Visibility and Analytics Capability

**What CISA requires:** Advanced automates analysis across some user and entity activity-log types and improves collection gaps. Optimal adds comprehensive situational awareness and behavior-based analytics.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> The NAC checklist states that production logs are forwarded to Splunk and analyzed in real time. This supports automated monitoring and a working Advanced level. Confirm identity sign-in/audit sources and correlation rules; comprehensive identity behavioral analytics required for Optimal are not shown.

**Checklist evidence:** **Security Information Event Monitoring:** “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Manager walkthrough:** NAC has the strongest direct evidence in this function because the checklist expressly reports real-time analysis in Splunk. To map the identity-specific Advanced criterion precisely, we still need to know whether Entra/ICAM sign-in, privileged and other identity-event types are part of that analysis.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS logs user activity and forwards security/application events for enterprise Splunk monitoring. This supports centralized visibility and provisional Advanced. Confirm automated identity-log correlation and behavior alerts; recording activity alone does not prove Advanced analytics.

**Checklist evidence:** **Cloud Platform Hardening:** “All user activity is logged.”

**Manager walkthrough:** STARS logging and recurring review are documented. The Advanced placement reflects the enterprise-wide monitoring context, but the documentation does not itself show identity-specific automated correlation. The SOC can identify the forwarded sources and active detections.

**Question for the team:** Are authentication failures, privileged account activity, suspicious sign-ins, and identity-related anomalies automatically analyzed in Splunk for both applications?

---

### 6. Automation and Orchestration Capability

**What CISA requires:** Advanced involves automation of identity orchestration across environments, including privileged and nonprivileged identities. Optimal entails comprehensive, integrated automation of identity handling based on behavior, enrollment and deployment requirements.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC inherits Azure AD/CEC identity administration and has an account-revocation requirement, supporting a working Advanced enterprise lifecycle model. Confirm automated provisioning, role changes and deprovisioning for user, privileged and service identities; a written revocation requirement alone is not automation evidence.

**Checklist evidence:** **Automated Access Revocation:** “Deprecated accounts are not currently present on the system. NAC is responsible for managing NAC team members.”

**Manager walkthrough:** Enterprise integration is the starting basis, but the NAC entry is not evidence that all account lifecycle operations are automated. In particular, a requirement for automated revocation is not proof that it operates. To support Advanced, the team should demonstrate a joiner/mover/leaver case and service-account handling.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS inherits EAD/ICAM account handling and the checklist describes HR-linked automatic disablement at termination. This directly supports identity lifecycle automation and provisional Advanced. Verify that STARS application roles, SQL privileges and service identities are also revoked automatically.

**Checklist evidence:** **Device Posture-Based Access, implementation discussion:** The checklist references AC-2(3), integration with USDA HR processes and automatic account disabling following personnel termination. **ISD Notes:** “Inherited by ICAM.”

**Manager walkthrough:** STARS has more concrete enterprise lifecycle evidence: automatic disabling of accounts as part of an HR-linked process. We must distinguish disabling enterprise sign-in from automatic deletion or revocation of STARS-local application authorizations and privileged identities.

**Question for the team:** If an employee's enterprise account is disabled, is NAC/STARS application access immediately revoked, including local roles and privileged accounts, without manual intervention?

---

### 7. Governance Capability

**What CISA requires:** Advanced implements enterprise-wide identity policies with some automation and periodic updates. Optimal fully automates and continuously enforces dynamic identity policies.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC applies enterprise ICAM/SSO policy and documents identity-assurance requirements, supporting centrally governed identity access and provisional Advanced. Confirm periodic policy updates and automated enforcement; continuous dynamic governance needed for Optimal is not documented.

**Checklist evidence:** **Identity Risk Profile:** “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

**Manager walkthrough:** Formal enterprise integration and the NAC identity-assurance crosswalk establish policy governance. The working Advanced rating relies on the broader inherited enterprise program; the checklist does not directly demonstrate automated periodic policy changes. ICAM should confirm that aspect.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses ICAM, an Access Control SOP, application roles and formal privileged-account approvals. These establish enterprise identity governance and a provisional Advanced baseline. Verify automated policy enforcement and recurring updates before claiming full Advanced implementation.

**Checklist evidence:** **Cloud Platform Hardening:** “Only Database Administrators (DBAs) and support personnel can have an account on the SQL Server.” The surrounding checklist narrative describes FNS-574 approval.

**Manager walkthrough:** STARS identifies explicit governing documents and controlled authorization for administrative access. These strongly support formal identity governance. The automated update/enforcement portion of the Advanced criterion still needs to be tied to an enterprise owner and mechanism.

**Question for the team:** Does ICAM periodically review and automatically enforce identity policies for NAC and STARS, or are policy changes primarily performed through manual reviews and change requests?

---

## Identity team-call checklist

These are the six primary questions to resolve as a group. The goal is to identify the **actual enforced enterprise control**, its application scope, and any user or asset exclusions.

- [ ] Does ICAM/eAuthentication enforce phishing-resistant MFA for every applicable NAC and STARS user?
- [ ] Can ICAM demonstrate automated identity-risk policies that actually influence access decisions?
- [ ] Does STARS maintain independent SQL Server, Linux or service-account credentials, and which local identities exist for NAC?
- [ ] Are privileged NAC and STARS authorizations session-based, time-limited, or approved through JIT/JEA/PIM?
- [ ] Does enterprise deprovisioning automatically remove application-level and privileged access, including STARS roles?
- [ ] Are identity-policy updates and identity-event analytics automated, and which logs/policies cover each application?

### Useful validation evidence

| Control owner | Evidence to request |
|---|---|
| ICAM/eAuthentication / CEC EAD | Authentication policy and MFA strengths by user population; exceptions; user/sign-in risk rules; sign-in enforcement |
| ICAM / identity governance | Identity-store inventory; source-of-truth mappings; account lifecycle and provisioning logs; privileged approval/expiry records |
| NAC app / Azure team | Enterprise application settings, managed identities, service principals, NAC-local authorization, conditional access policy targeting (read-only if authorized) |
| STARS app / FNA AVS | FNS Common DB role management, DB/OS/service identities, termination workflow, privileged access approvals |
| SOC / Splunk | Identity-related log sources, analytics detections, correlation rules and review coverage for NAC and STARS |

## Devices pillar: detailed notes

> **Enterprise-aware preliminary working draft.** This Devices section uses the same format as Identity. NAC Azure PaaS and STARS FNA AVS are different hosting architectures. Inherited CEC/DISC services count only when shown to apply to the FNA AVS deployment. Higher working levels remain provisional where the precise CISA characteristic is not yet demonstrated. Missing direct access to enterprise-managed FNA AVS or inherited-control evidence is a follow-up item, not proof that the control is absent.

**Framework:** [CISA Zero Trust Maturity Model v2, Devices (Table 3)](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf).

### Devices maturity summary

| Function | NAC maturity | STARS maturity |
|---|---|---|
| Policy Enforcement and Compliance Monitoring | **Optimal (provisional)** | **Advanced (provisional)** |
| Asset and Supply Chain Risk Management | **Initial** | **Initial** |
| Resource Access | **Optimal (provisional)** | **Advanced (provisional)** |
| Device Threat Protection | **Optimal (provisional)** | **Advanced (provisional)** |
| Visibility and Analytics | **Advanced** | **Advanced (provisional)** |
| Automation and Orchestration | **Advanced** | **Advanced (provisional)** |
| Governance | **Advanced** | **Advanced (provisional)** |

**Priority validation:** NAC's PaaS-derived Optimal ratings, especially Resource Access, are discussion baselines. Azure PaaS does not itself demonstrate real-time device-risk decisions, comprehensive compliance enforcement or unified threat protection.

---

### 1. Policy Enforcement and Compliance Monitoring

**What CISA requires:** Initial provides basic device attributes and configuration actions. Advanced uses verified device information and automation for most devices/virtual assets. Optimal continuously verifies compliance and enforces security policy across the complete asset lifecycle.

#### NAC | **<u>OPTIMAL</u>** (provisional)

**Excel-ready note**

> **OPTIMAL**
>
> NAC's Azure PaaS assets are evaluated through Defender security posture findings, providing centralized virtual-asset compliance visibility. Optimal is a provisional PaaS-oriented rating: verify continuous policy enforcement and remediation throughout each applicable resource lifecycle, not merely detection of unhealthy settings.

**Checklist evidence:** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

**Manager walkthrough:** CISA evaluates asset characteristics, verified security posture and lifecycle policy enforcement. NAC has a platform-managed control boundary, but Defender findings alone do not establish continuous enforcement. The high rating must be substantiated by actual Azure Policy settings and a representative remediation workflow.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS runs on FNA AVS; its checklist documents centrally updated antivirus, host baselines, Tenable and Tanium, with some CEC/DISC patch services reported. These support a centrally managed Advanced compliance baseline. Verify actual FNA AVS host coverage, verified posture, enforcement and manual Linux exceptions.

**Checklist evidence:** *VM/Server Hardening* : “virus definitions are automatically updated daily using a centrally managed update server.”

**Manager walkthrough:** The current platform is FNA AVS, not DISC PaaS. Named enterprise patching and security services can count if they actually cover these FNA AVS hosts. Advanced requires verification of effective asset compliance and automated enforcement, which must be demonstrated by the responsible FNA AVS and shared-control teams.

**Meeting question (Devices):** Can NAC's Azure team demonstrate continuous policy evaluation and enforcement? Can FNA AVS and applicable shared-control owners identify verified STARS host compliance, patch coverage and Linux exceptions?

---

### 2. Asset and Supply Chain Risk Management

**What CISA requires:** Initial tracks physical and some virtual assets and establishes supply-chain policies and baselines. Advanced expands enterprise inventory and vendor/acquisition/third-party verification; Optimal adds comprehensive automated supply-chain risk analysis.

#### NAC | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> NAC inventories its PaaS resources in Azure and documents them in the SSP/CM Plan, satisfying the inventory foundation for Initial. The checklist does not establish supplier, third-party and acquisition risk verification needed to support Advanced.

**Checklist evidence:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Manager walkthrough:** CISA assesses more than Azure Resource Graph-style inventory. Supplier and acquisition controls are important, and the present checklist supports initial inventory without proving the higher supply-chain processes.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS documents FNA AVS system hardware/software/VM inventories and vendor end-of-life/vulnerability monitoring, supporting Initial asset and lifecycle awareness. Ask enterprise SCRM for vendor/acquisition verification before considering Advanced.

**Checklist evidence:** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

**Manager walkthrough:** STARS inventories assets and monitors vulnerabilities and technology lifecycle. The system's inherited enterprise procurement/SCRM controls need to be identified before moving beyond Initial.

**Meeting question (Devices):** Which USDA/FNA supplier, acquisition, vendor and component risk processes apply to NAC and STARS, and can teammates point to resulting assessments or SBOMs?

---

### 3. Resource Access

**What CISA requires:** Initial uses device or virtual-asset characteristics to approve access; Advanced verifies those characteristics; Optimal uses real-time device/virtual-asset risk analytics in access decisions.

#### NAC | **<u>OPTIMAL</u>** (provisional)

**Excel-ready note**

> **OPTIMAL**
>
> NAC uses enterprise identity/Azure resource access, but the checklist only states that no client devices are deployed within the application environment. Optimal is a meeting baseline, **not confirmed**: CISA requires real-time device/virtual-asset risk used in access decisions. Obtain the enforced ICAM/Entra device-risk policy or revise the rating.

**Checklist evidence:** *Device Posture-Based Access* : “No client devices are deployed in the environment.”

**Manager walkthrough:** This row is about device posture affecting resource access, not just PIV, RBAC or SSO. NAC's absence of locally deployed clients cannot by itself demonstrate the Optimal requirement. This is the top item requiring confirmation.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS lists Device Posture-Based Access as inherited from ICAM for its FNA AVS environment. Advanced is provisional until a verified device certificate, managed-device or compliance attribute is shown to affect access. Enterprise authentication alone is insufficient.

**Checklist evidence:** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Manager walkthrough:** FNA AVS does not inherently prove device posture-based access. The checklist attributes the control to ICAM. An access decision must actually use independently verified device/virtual-asset characteristics before Advanced can be substantiated.

**Meeting question (Devices):** Does ICAM/Entra/VPN require and verify device certificates, managed status, compliance or device risk for NAC and STARS? Are live risk signals considered?

---

### 4. Device Threat Protection

**What CISA requires:** Initial automates some installation or updating of device protections. Advanced consolidates threat protection centrally across most assets; Optimal integrates enterprise threat protection with policy enforcement and compliance monitoring.

#### NAC | **<u>OPTIMAL</u>** (provisional)

**Excel-ready note**

> **OPTIMAL**
>
> NAC reports Defender enabled for its PaaS resource types and has no application-managed endpoint fleet. This supports platform-integrated protection and a provisional Optimal architectural fit. Verify actual resource-plan coverage, central security-policy enforcement and compliance monitoring before confirming Optimal.

**Checklist evidence:** *Endpoint Security/AV* : “No endpoints that would require antivirus software exist on NAC. Defender is enabled for all devices and resource types.”

**Manager walkthrough:** NAC should be evaluated against the Azure resources it actually owns, not against endpoint agents it cannot deploy to the PaaS host. The checklist verifies cloud Defender usage, while CISA Optimal needs integrated enforcement and monitoring beyond tool presence.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS hosts are reported to use Defender AntiMalware, Tanium, Tenable and automatically updated antivirus. This supports consolidated enterprise threat protection and working Advanced. Confirm Windows/Linux enrollment and central enforcement; fully integrated policy and compliance capabilities are not yet demonstrated.

**Checklist evidence:** *VM/Server Hardening* : “STARS Legacy employs Microsoft Defender AntiMalware.”

**Manager walkthrough:** The controls apply to FNA AVS server and virtual-machine assets rather than a DISC-managed PaaS environment. Named enterprise tools support Advanced as a working level, but the installed tools and response processes must be verified against the actual host inventory.

**Meeting question (Devices):** Which Defender plans cover each NAC PaaS resource type? Are all STARS Windows/Linux hosts covered by Defender, Tanium and Tenable, and what automatic response is configured?

---

### 5. Visibility and Analytics

**What CISA requires:** Advanced automates asset inventory, endpoint or virtual-asset monitoring and anomaly detection. Optimal adds comprehensive monitoring and real-time asset lifecycle/provisioning analysis across the enterprise.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC maintains an Azure resource inventory with Defender posture and Azure logging/analytics, supporting automated virtual-asset visibility and working Advanced. Verify anomaly detections and coverage across resource provisioning and retirement before considering Optimal.

**Checklist evidence:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Manager walkthrough:** CISA wants automated information about assets themselves. NAC has Azure inventory and analytics, but the team should verify concrete alert/detection rules and whether new or deleted resources are tracked.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS inventories FNA AVS virtual servers and uses Tanium, Tenable and enterprise logging, supporting Advanced asset-monitoring visibility. Confirm coverage across all servers and automated endpoint anomaly detection; a tool inventory alone is not evidence of those analytics.

**Checklist evidence:** *VM/Server Hardening* : “We have Tanium in place”

**Manager walkthrough:** The underlying asset population is FNA AVS. Inventory and agent-based host visibility should be validated there; earlier DISC references do not prove current tool coverage. Automated anomaly detection remains the deciding Advanced feature.

**Meeting question (Devices):** Can we show device/virtual-asset inventory completeness, active monitoring and anomaly detections for NAC Azure resources and STARS Windows/Linux servers?

---

### 6. Automation and Orchestration

**What CISA requires:** Initial uses scripts/tools for provisioning and registration. Advanced implements monitoring and enforcement to identify and manually isolate noncompliant assets; Optimal fully automates isolation, remediation and lifecycle handling.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC uses managed PaaS resources and meeting-reported infrastructure-as-code, supporting automated provisioning and configuration. Advanced remains provisional until monitoring and isolation of noncompliant virtual assets are demonstrated; full self-remediation would be needed for Optimal.

**Checklist evidence:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Manager walkthrough:** CISA device orchestration includes detection and enforcement, not just generic app CI/CD. NAC PaaS and meeting-described IaC support the working level, but one actual compliance incident or runbook is needed.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses centrally managed host scanning, patch-related processes and automatic antivirus updates on its FNA AVS estate, supporting enterprise automation. To confirm Advanced, demonstrate detection and isolation of noncompliant servers and identify manual Linux/patching exceptions.

**Checklist evidence:** *PKI Management / VM/Server Hardening* : “For the most part, OS patches/etc. are handled via satellite server managed by CEC/DISC.”

**Manager walkthrough:** Map the CEC/DISC patching statement to the current FNA AVS inventory before crediting it. This CISA function also requires detecting and acting on noncompliance, so ask for a representative STARS FNA AVS remediation runbook or ticket.

**Meeting question (Devices):** When an asset is noncompliant, which tool detects it and which team isolates, remediates and deprovisions it? Which actions occur automatically?

---

### 7. Governance

**What CISA requires:** Advanced establishes enterprise-wide virtual-asset lifecycle policies, accountability and some automated enforcement. Optimal automates lifecycle governance for all applicable network-connected assets.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC combines SSP/CM policy, Azure resource inventory and automated Defender posture review, supporting centralized asset governance and provisional Advanced. Show which lifecycle policies are automatically enforced and how exceptions are resolved; Optimal needs broad automated lifecycle enforcement.

**Checklist evidence:** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

**Manager walkthrough:** NAC combines documented enterprise requirements and cloud posture monitoring. Advanced calls for some automatic policy enforcement, so actual Azure policy assignments and exceptions must be checked.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS servers follow SSP/CM records, secure baselines, enterprise vulnerability management and change control. This supports enterprise asset governance and working Advanced; verify automatic policy enforcement and ownership of any CEC/DISC shared control.

**Checklist evidence:** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

**Manager walkthrough:** The current FNA AVS virtual-machine estate is the asset lifecycle scope. Documented baseline and change-control requirements support governance, while the team must verify which policies are automatically enforced and who owns each common control.

**Meeting question (Devices):** Which enterprise device/asset lifecycle policies are automatically enforced for NAC and STARS, and how are exceptions or manual remediation steps governed?

---

## Devices team-call checklist

- [ ] Can NAC's Azure team demonstrate continuous policy evaluation and enforcement? Can FNA AVS and applicable shared-control owners identify verified STARS host compliance, patch coverage and Linux exceptions?
- [ ] Which USDA/FNA supplier, acquisition, vendor and component risk processes apply to NAC and STARS, and can teammates point to resulting assessments or SBOMs?
- [ ] Does ICAM/Entra/VPN require and verify device certificates, managed status, compliance or device risk for NAC and STARS? Are live risk signals considered?
- [ ] Which Defender plans cover each NAC PaaS resource type? Are all STARS Windows/Linux hosts covered by Defender, Tanium and Tenable, and what automatic response is configured?
- [ ] Can we show device/virtual-asset inventory completeness, active monitoring and anomaly detections for NAC Azure resources and STARS Windows/Linux servers?
- [ ] When an asset is noncompliant, which tool detects it and which team isolates, remediates and deprovisions it? Which actions occur automatically?
- [ ] Which enterprise device/asset lifecycle policies are automatically enforced for NAC and STARS, and how are exceptions or manual remediation steps governed?

### Evidence owners

| Owner | Evidence to request |
|---|---|
| NAC Azure platform/security | Azure Policy and Defender coverage, compliance results, remediation, resource inventory, lifecycle automation and exceptions |
| ICAM / Entra / enterprise VPN | Access-time device certificate, managed/compliant-device and risk-check policy scope, plus actual enforcement decisions |
| FNA AVS platform and verified CEC/DISC common-control owners | STARS Windows/Linux inventories, Defender/Tanium/Tenable coverage, patching and baseline management, host isolation/remediation procedures |
| SOC / Splunk | Asset-related telemetry feeds, alerts/anomaly rules, monitoring and response history |
| Procurement / SCRM | Vendor, acquisition, third-party software and supply-chain controls applicable to both systems |

**Next review after Devices:** Networks, then Applications/Workloads and Data.

## Networks pillar: detailed notes

> **Preliminary enterprise-aware working draft.** Network maturity includes application-specific architecture and documented USDA, Azure and DISC/CEC inherited network controls. Advanced ratings are working calibration levels discussed with Mike, not a substitute for evidence of dynamic enforcement, anomaly analytics, automated network changes or resilience. A source establishing PaaS/DISC hosting alone does not demonstrate those advanced functions.

**Reference:** [CISA Zero Trust Maturity Model v2, Networks (Table 4)](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf).

### Networks maturity summary

| Function | NAC maturity | STARS maturity |
|---|---|---|
| Network Segmentation | **Advanced (provisional)** | **Initial** |
| Network Traffic Management | **Initial** | **Initial** |
| Traffic Encryption | **Advanced (provisional)** | **Initial** |
| Network Resilience | **Advanced (provisional)** | **Advanced (provisional)** |
| Visibility and Analytics | **Advanced (provisional)** | **Advanced (provisional)** |
| Automation and Orchestration | **Advanced (provisional)** | **Advanced (provisional)** |
| Governance | **Advanced (provisional)** | **Advanced (provisional)** |

**Primary evidence limitations:** NAC's Network Segmentation status was marked Planned in the reviewed checklist; WAF coverage reportedly excludes APIM. STARS Encryption in Transit was marked Partially Implemented, with internal AJP/8009 mentioned. PaaS/DISC provider capabilities are credited when they apply, but features not shown as configured remain to be checked.

---

### 1. Network Segmentation

**What CISA requires:** Initial begins isolating critical workloads and constraining connectivity to least-function principles. Advanced expands endpoint/application profile isolation using ingress/egress micro-perimeters and service-specific interconnections. Optimal extensively segments by application profile and uses dynamic, just-in-time connectivity.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC uses Azure VNets/private connectivity and defined gateway/APIM access paths, supporting finer application-specific boundaries and a working Advanced segmentation level. Reconcile the checklist's Planned segmentation status and prove effective ingress/egress micro-perimeters; Optimal would require dynamic JIT connections.

**Checklist evidence:** **Limiting Public Access, implementation narrative:** “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.” **Status caveat:** The separate Network Segmentation control was marked Planned in the reviewed checklist.

**Manager walkthrough:** CISA distinguishes merely having network boundaries from fine-grained ingress/egress isolation tailored to applications. NAC has virtual networks, private connectivity and gateway-level controls, and that supports an Advanced working hypothesis beyond a single static perimeter. To defend it, show the deployed rule and connection architecture for most relevant workloads. Resolve the Planned segmentation status and the reported APIM exception rather than assuming universal microsegmentation.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS runs on FNA AVS with separate web/app/database tiers and an OSA/ORA DMZ, establishing isolation of critical services consistent with Initial. Application-specific micro-perimeters needed for Advanced are not documented; verify current FNA AVS rules and topology.

**Checklist evidence:** **Firewall/IDS/IPS, implementation narrative:** “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Manager walkthrough:** STARS has directly documented internal zones and separate public-facing OSA/ORA DMZs. This is specific, useful evidence for isolating critical components. It does not by itself show that most application endpoints use micro-perimeters, which is the higher stage. DISC may have additional inherited controls, but those need a diagram or policy example.

**Meeting question (Networks):** Can we review NAC's current VNets/subnets, NSGs, private endpoints, APIM/WAF paths and Planned segmentation status? For STARS, can DISC show whether segmentation extends beyond the three-tier/DMZ design into application-specific micro-perimeters?

---

### 2. Network Traffic Management

**What CISA requires:** Initial establishes application profiles with distinct traffic-management features and begins expanding profiles across mission-critical applications with periodic review. Advanced dynamically adjusts network rules and configurations following automated risk-aware application-profile assessments. Optimal continuously reconfigures network rules based on mission criticality and evolving application-profile needs.

#### NAC | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> NAC uses Azure VNet/APIM and routing controls to define application traffic paths, supporting an Initial traffic-management baseline. Periodic application traffic-profile reviews and dynamic risk-driven rule adjustment needed for higher stages are not documented.

**Checklist evidence:** **Limiting Public Access, implementation narrative:** “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Manager walkthrough:** This is not simply a question of whether a firewall exists. The model asks for application traffic profiles and increasing degrees of automated profile-based rule management. NAC clearly has configured traffic-control paths, but we cannot point to a scheduled profile assessment or automated rule optimization in the checklist. Initial is the responsible baseline until those processes are demonstrated.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS FNA AVS traffic uses defined protocols, ports and firewall/DMZ boundaries, supporting basic application traffic controls at Initial. Ask the network owner for application profiles and reviews; dynamic risk-based traffic changes are not established.

**Checklist evidence:** **Network Segmentation, implementation excerpt:** “AJP over 8009” (identified as one of the documented internal service communications).

**Manager walkthrough:** STARS has clearly bounded network paths and named protocols, supported by DISC firewall/IDS infrastructure. That demonstrates defined service traffic flows. Advanced requires the provider to show dynamic changes tied to assessed application risk or criticality, not merely preapproved static firewall rules.

**Meeting question (Networks):** Do NAC and STARS have documented application traffic profiles and periodic reviews? Can Azure or DISC show automated network rule changes based on risk, application need or mission criticality?

---

### 3. Traffic Encryption

**What CISA requires:** Initial begins encrypting external and internal application traffic and formalizes key-management rules. Advanced broadly encrypts internal/external application traffic and automates key or certificate rotation while introducing cryptographic agility. Optimal extends protection with enterprise-wide best-practice algorithms and robust ongoing cryptographic adaptation.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC's checklist reports HTTPS/TLS 1.2 for function and web apps. Broad encrypted application transport supports a working Advanced level, pending verification of internal paths, certificate/key rotation and cryptographic agility.

**Checklist evidence:** **Encryption in Transit, implementation excerpt:** “all function apps and web applications are configured for both HTTPS using TLS 1.2”

**Manager walkthrough:** NAC's source directly confirms encryption for web and function apps. Advanced calls for broad internal/external encryption plus automation in keys/certificates and cryptographic agility. Azure offers those mechanisms, but we should inspect the actual certificate rotation, service communication and minimum TLS configurations to confirm the higher stage.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS uses HTTPS/TLS, SQL/IPsec and PKI protections for some traffic, supporting Initial encryption. The checklist marks transit encryption Partial and identifies AJP/8009; verify those internal connections before considering Advanced.

**Checklist evidence:** **Encryption in Transit / PII Storage and Protection, implementation narrative:** “All PII data is encrypted at rest and in transit.” **Status and scope caveat:** Encryption in Transit is also marked Partially Implemented; Network Segmentation identifies “AJP over 8009.”

**Manager walkthrough:** STARS has explicit encryption protections but also an unresolved Partial control status and internal connection details. That limits the defensibility of Advanced. The question is not just whether sensitive PII is encrypted in selected flows, but whether all applicable application transport paths are protected and how cryptographic keys are managed.

**Meeting question (Networks):** For NAC, which internal service-to-service paths and certificates/keys are encrypted and automatically rotated? For STARS, what remains Partially Implemented, and is AJP/8009 protected end to end?

---

### 4. Network Resilience

**What CISA requires:** Initial expands resilience and availability mechanisms for additional applications beyond only mission-critical systems. Advanced dynamically manages availability and resilience for the majority of applications. Optimal integrates holistic delivery/availability awareness and changes resource allocations proportionately to mission needs.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC runs on Azure PaaS with managed service availability options, supporting a provisional Advanced resilience baseline. Verify actual configured redundancy, recovery/failover and dynamic availability rather than inferring them from the provider.

**Checklist evidence:** **Complete Inventory, implementation narrative:** “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.” **Evidence caveat:** This establishes managed hosting, not configured redundancy or dynamic resilience.

**Manager walkthrough:** Azure PaaS can provide robust availability, but CISA Advanced specifically asks for dynamic resilience across the majority of applications. The source confirms a managed platform architecture, not the actual NAC redundancy deployment or dynamic failover. The working Advanced score rests on inheritance and requires targeted Azure checks, not a claim that every service has zone redundancy.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS runs on FNA AVS; the checklist describes clustering and historical backup/DR provisions. Advanced is provisional until current FNA AVS failover, redundancy and dynamic service availability are verified; old DISC hosting claims are not current architecture evidence.

**Checklist evidence:** **PKI Management, implementation excerpt:** “the STARS information system is fully hosted at the DISC environment.” **Related checklist evidence:** The Firewall/IDS/IPS narrative describes clustered web/application servers and disaster recovery.

**Manager walkthrough:** STARS is supported by clustered application components and DISC disaster-recovery provisions. Those are real resilience features and support a high best-fit baseline. The precise higher-stage requirement is dynamic management of availability for most applications, so ask DISC about failover behavior, recovery drills and how capacity adapts during outages.

**Meeting question (Networks):** What NAC Azure redundancy, failover and disaster-recovery settings are actually configured? Does DISC dynamically adjust STARS availability or mainly rely on fixed clusters and DR procedures? Can we review recent failover-test evidence?

---

### 5. Visibility and Analytics

**What CISA requires:** Initial uses known-indicator network monitoring and begins correlating telemetry across traffic types or environments. Advanced deploys anomaly-based network detection, multiple telemetry-source correlation, automated analysis and threat-hunting capability across network environments. Optimal adds automated enterprise-wide communication visibility and correlation across all detection sources.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC forwards production logs to Splunk for real-time analysis and uses Azure monitoring, supporting working Advanced visibility. Confirm network-specific flow/WAF/firewall sources, anomaly detections and correlation rather than assuming all security logs are network analytics.

**Checklist evidence:** **Security Information Event Monitoring, implementation narrative:** “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Manager walkthrough:** The critical difference between network visibility and generic logging is the source and analytic content. NAC has directly documented real-time Splunk analysis. That gives strong supporting evidence, but we still need WAF, firewall, NSG/flow and other network-specific log coverage plus anomaly detection and automated correlation to map the CISA Advanced statement exactly.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS is covered by documented application/host logging and reported enterprise firewall/IDS and Splunk monitoring. This supports provisional Advanced network visibility; verify active FNA AVS network sensor feeds and automated anomaly correlation.

**Checklist evidence:** **Security Information Event Monitoring / Application Audit Logging, ISD Notes:** “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Manager walkthrough:** STARS has IDS/firewall protection and recorded Splunk/threat-hunting enrollment, so an enterprise-wide visibility benefit is plausible. We need the SOC/DISC owner to identify which network sensor events are delivered and which rules actually correlate or detect network anomalies. The checklist contains some telemetry ownership gaps that should be acknowledged.

**Meeting question (Networks):** What NAC Azure WAF/NSG/flow/firewall diagnostics and STARS DISC firewall/IDS events are monitored centrally? Which automated anomaly rules and cross-source correlations cover each system?

---

### 6. Automation and Orchestration

**What CISA requires:** Initial uses automated methods to configure/manage some network resource lifecycles. Advanced uses automated change management, such as CI/CD, to manage network configuration and respond to policy/protection changes. Optimal fully defines networking as code and automates initiation, expiration and lifecycle changes of connectivity.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC uses Azure network controls and meeting-reported IaC, providing a foundation for automated configuration management and working Advanced. Confirm actual network deployment pipelines, policy-driven changes and rule expiry; platform capability alone is not implementation.

**Checklist evidence:** **Limiting Public Access, implementation narrative:** “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.” **Evidence caveat:** Infrastructure-as-code is a meeting-reported practice, not established by this excerpt.

**Manager walkthrough:** CISA Advanced is not satisfied merely because Azure can be programmed. We need actual automated network configuration changes, ideally the policy or deployment mechanism. The meeting suggests IaC for NAC, so Advanced is a reasonable place to start, but not yet final. Optimal adds comprehensive network-as-code and automated connection lifecycle handling.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS networking has managed firewall/routing controls and formal change processes. Advanced is provisional because the checklist does not show automated network configuration changes; obtain FNA AVS/network-owner tooling and deployment evidence.

**Checklist evidence:** **PKI Management, implementation excerpt:** “the STARS information system is fully hosted at the DISC environment.” **Evidence caveat:** This identifies provider hosting, not automated network changes.

**Manager walkthrough:** STARS's DISC-managed infrastructure means the enterprise provider may implement this capability on behalf of the application. Provider ownership alone is not proof of dynamic network changes. To substantiate Advanced, ask for change workflow artifacts, automation schedules, network policy deployments and examples from DISC.

**Meeting question (Networks):** Does NAC maintain network controls in IaC and automated deployments? Does DISC use automated network change management for STARS, or primarily manual firewall rule requests? Are temporary rules automatically expired?

---

### 7. Governance

**What CISA requires:** Initial begins tailoring network policies to individual segments and inherited enterprise rules. Advanced introduces automation for tailored policy implementation beyond a perimeter-first model. Optimal uses enterprise-wide network policies with dynamic, workflow-responsive updates and secure external connections.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC applies enterprise cloud-network rules using VNets, gateway and WAF controls, including a documented APIM exception. This supports tailored policy governance and provisional Advanced. Confirm automated enforcement and exception reviews; a firewall alone does not prove Advanced automation.

**Checklist evidence:** **Firewall/IDS/IPS / Web Application Firewall, implementation excerpt:** “WAF is in place and configured EXCEPT for APIM.”

**Manager walkthrough:** The governance criterion looks at implementation of tailored network policies and increasing automation, not just whether a policy PDF exists. NAC has application-specific Azure protections and an explicitly described APIM exception. We need evidence of policy implementation automation and reviewed exceptions before concluding the full Advanced criterion is present.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS's FNA AVS DMZ, firewall segmentation and change-control requirements establish tailored network governance. Advanced is provisional until automated policy deployment and exception review are demonstrated by its actual network owner.

**Checklist evidence:** **Firewall/IDS/IPS, implementation narrative:** “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Manager walkthrough:** STARS demonstrates inherited enterprise rules plus system-specific DMZ and firewall policy application. It is reasonable to credit the DISC/USDA governance model, but CISA Advanced also asks for automated tailored-policy enforcement. We need the provider's actual change and policy enforcement mechanism, rather than assuming all hosted services use one.

**Meeting question (Networks):** Who approves and enforces NAC Azure network policies and STARS DISC firewall rules? Are application-specific policies deployed automatically, how are exceptions reviewed, and what is the disposition of NAC's APIM WAF exception?

---

## Networks team-call checklist

Focus on questions that would materially change an Initial/Advanced level. For any inherited DISC or USDA network capability, capture **who owns the control, which NAC/STARS components it covers, what automated mechanism operates, and what artifact verifies it**.

- [ ] Confirm NAC's deployed VNet/subnet, NSG, private endpoint, APIM/Application Gateway/WAF architecture and reconcile the checklist's Planned Network Segmentation status.
- [ ] Obtain STARS's current DISC segmentation and OSA/ORA DMZ diagram, including any application-specific ingress/egress micro-perimeters.
- [ ] Determine whether NAC/STARS application traffic profiles undergo periodic review or drive automated firewall/routing changes.
- [ ] Resolve STARS Encryption in Transit: Partially Implemented, including AJP/8009, and verify NAC internal TLS paths and certificate/key rotation.
- [ ] Identify actual NAC Azure resilience settings and STARS DISC failover, clustering and DR test results, including whether availability adapts dynamically.
- [ ] List NAC network diagnostic sources and STARS DISC firewall/IDS data sent to Splunk, plus network-specific anomaly detection and correlation rules.
- [ ] Demonstrate NAC networking IaC/CI/CD or DISC network automation, including change records, temporary rule expiration and policy enforcement ownership.
- [ ] Confirm Azure/DISC network governance processes, automation, exception reviews and the NAC WAF/APIM exception.

### Network evidence owners

| Owner | What to request |
|---|---|
| NAC Azure network/cloud team | Current network topology, effective NSG/route rules, VNet/peering/private endpoint inventory, APIM and WAF association, network policy compliance |
| NAC DevOps/security team | Azure network infrastructure-as-code and deployment runs, approved changes, automation triggers, temporary-rule expiration |
| DISC/CEC network engineering | STARS DMZ tiers, segmentation/firewall/IDS architecture, actual application service paths, automated/manual rule-management processes |
| DISC continuity / application hosting | STARS cluster and DR configuration, resilience objectives, failover exercises and capacity adaptation |
| ICAM, enterprise VPN and access engineering | Connection/access boundaries where identity/device posture conditions also regulate network-resource access |
| Enterprise SOC / Splunk | Azure gateway/WAF/flow/firewall sources, STARS DISC IDS/firewall telemetry, automated anomaly detections and correlation rules |
| Enterprise network governance | Applicable segmentation/encryption policies, cloud/DISC exceptions, policy review cadence and enforcement evidence |

**Next review after Networks:** Applications/Workloads, followed by Data.

## Applications/Workloads pillar: detailed notes

> **Enterprise-aware preliminary working draft.** Documented application controls and inherited USDA/ICAM, Azure, DISC/CEC, AppSec and SOC capabilities inform the working scores. Higher ratings remain provisional where the checklist does not establish each CISA characteristic. **An automated security scan is not proof of runtime threat prevention, and CI/CD testing is not proof of automatic application reconfiguration.**

**Framework:** [CISA Zero Trust Maturity Model v2, Applications and Workloads (Table 5)](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf).

### Applications/Workloads maturity summary

| Function | NAC maturity | STARS maturity |
|---|---|---|
| Application Access | **Advanced** | **Advanced (provisional)** |
| Application Threat Protections | **Advanced** | **Advanced (provisional)** |
| Accessible Applications | **Advanced** | **Advanced (provisional)** |
| Secure Application Development and Deployment Workflow | **Advanced** | **Initial** |
| Application Security Testing | **Optimal (provisional)** | **Advanced (provisional)** |
| Visibility and Analytics | **Advanced** | **Advanced (provisional)** |
| Automation and Orchestration | **Advanced** | **Advanced (provisional)** |
| Governance | **Advanced** | **Advanced (provisional)** |

**High-priority validation:** NAC's SAST/DAST integration is explicitly documented, but the Optimal testing level needs present-day pipeline proof. STARS has a documented Legacy-versus-3.0 testing discrepancy. NAC's WAF statement includes an APIM exception. Application orchestration needs evidence of configuration response, not simply hosted services.

---

### 1. Application Access

**What CISA requires:** Advanced automates context-aware application access, expiry and least privilege; Optimal continuously reevaluates access using real-time risk and behavior.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC integrates application sign-in with Azure AD/CEC SSO and access-control requirements, supporting centralized access and working Advanced. Confirm contextual authorization, privilege expiry and per-request least-privilege checks; authentication alone does not demonstrate these.

**Checklist evidence:** **SSO for Cloud Access:** “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Manager walkthrough:** This row assesses authorization for application actions rather than proof of login alone. NAC's centralized enterprise authentication is strong foundational evidence; however, to defend Advanced specifically we need contextual decisions, expiry and least-privilege policy examples. SSO alone does not establish them.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses EAD/eAuth plus application roles in FNS Common DB and controlled DBA access, supporting need-based application authorization and working Advanced. Confirm session/device/time-based decisions and automatic entitlement expiration.

**Checklist evidence:** **Cloud Platform Hardening:** “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

**Manager walkthrough:** STARS role-based permissions and restricted SQL access show meaningful access governance, but CISA's Advanced access wording also concerns contextual and expiring authorization. Check how role decisions are evaluated and revoked.

**Meeting question (Applications/Workloads):** Do NAC or STARS evaluate device compliance, user risk, time or session conditions when authorizing application actions? Can a privileged role automatically expire?

---

### 2. Application Threat Protections

**What CISA requires:** Advanced integrates threat protections into all application workflows for some targeted/application-specific threats. Optimal uses advanced real-time content-aware protection tailored to sophisticated attacks.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC has WAF/gateway controls and cloud security tooling, which provide application-specific defenses supporting working Advanced. The checklist excludes APIM from WAF coverage; confirm protection of that endpoint and other workflows before claiming full Advanced scope.

**Checklist evidence:** **Web Application Firewall / Firewall/IDS/IPS:** “WAF is in place and configured EXCEPT for APIM.”

**Manager walkthrough:** Separate vulnerability testing from live application defenses. SAST/DAST discovers weaknesses; WAF and runtime controls may block attacks. NAC's APIM exception means we cannot claim full runtime workflow protection without a component-by-component coverage map.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS applications benefit from reported firewall/IDS defenses and Invicti/SonarQube testing. These support layered protection and provisional Advanced, but a scanner is not runtime enforcement; verify an actual Layer 7 WAF for OSA/ORA and other external paths.

**Checklist evidence:** **Host Audit Logging, ISD Notes:** “STARS is being scanned through Invicti.”

**Manager walkthrough:** STARS has application scanning and enterprise perimeter/IDS controls, but 'firewall' is not necessarily a Layer 7 WAF. Confirm OSA/ORA WAF coverage and whether rules are actually enforced.

**Meeting question (Applications/Workloads):** Which NAC endpoints, including APIM, and which STARS OSA/ORA applications use enforcing WAF or other application-specific runtime threat protections?

---

### 3. Accessible Applications

**What CISA requires:** Advanced makes most mission-critical applicable applications accessible to authorized users over open public network connections where needed; Optimal extends secure accessibility to all applicable applications and authorized devices.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC routes authorized access through Azure gateway/APIM while restricting direct backend exposure, supporting protected application availability and provisional Advanced. Confirm which mission-critical apps are accessible to each user population to establish the 'most applications' criterion.

**Checklist evidence:** **Limiting Public Access:** “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Manager walkthrough:** CISA is assessing secure accessibility, not simply network isolation. The NAC checklist's public-access wording should be reconciled with how authorized users reach the actual app through APIM or gateways. Count applicable applications rather than assuming all are accessible.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS provides external OSA/ORA access through a DMZ while keeping backend FNA AVS tiers restricted. This supports protected accessibility and working Advanced. Verify whether most applicable critical STARS functions have authorized access paths.

**Checklist evidence:** **Firewall/IDS/IPS:** “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Manager walkthrough:** OSA/ORA demonstrate that external functions can be offered through protected connections. We still need to establish whether these represent most relevant mission-critical functions before finalizing Advanced.

**Meeting question (Applications/Workloads):** Which mission-critical NAC and STARS applications are accessible to authorized internal, external and partner users through public HTTPS gateways versus private/VPN connections?

---

### 4. Secure Application Development and Deployment Workflow

**What CISA requires:** Initial establishes separate development, test and production environments with controlled CI/CD deployment. Advanced coordinates developer/security/operations roles and removes direct developer access to production deployment. Optimal emphasizes immutable redeployment.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC's checklist documents CI/CD-integrated SAST/DAST and separated release environments, supporting an integrated deployment workflow and working Advanced. Verify developer production privileges, independent release approval and environment separation.

**Checklist evidence:** **Static Application Security Testing / SDLC Security Capabilities:** “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Manager walkthrough:** Security tools in CI/CD support an integrated workflow, but Advanced specifically requires defined duties and restricted production deployment rights. Ask for actual role permissions and required gates, not just a screenshot of the pipeline.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS documents Agile SDLC, QA/UAT/staging and formal change requests, supporting Initial controlled development and deployment. Automated pipelines and developer/production separation are not established consistently for Legacy and STARS 3.0.

**Checklist evidence:** **Change Control Board:** “Application Teams are required to submit Change Requests” (**requirement-only excerpt; implementation evidence also describes Agile tools and QA/UAT/staging for STARS 3.0**).

**Manager walkthrough:** The documented Agile process and QA/UAT/Stage are useful Initial evidence; avoid assuming STARS Legacy shares all 3.0 delivery practices or that Change Requests automatically enforce deployment restrictions.

**Meeting question (Applications/Workloads):** Can NAC developers deploy to production without separate approval? Which STARS Legacy and STARS 3.0 CI/CD pipelines, environment gates and production privileges actually exist?

---

### 5. Application Security Testing

**What CISA requires:** Advanced integrates application testing into development/deployment with regular dynamic testing. Optimal automates comprehensive security testing throughout the SDLC and routinely tests deployed applications throughout the applicable enterprise scope.

#### NAC | **<u>OPTIMAL</u>** (provisional)

**Excel-ready note**

> **OPTIMAL**
>
> NAC reports SonarQube on every commit and CI/CD-integrated SAST/DAST with Invicti, supporting a provisional Optimal testing model across the development lifecycle. Confirm current scan runs, release gates and deployed-app coverage; enterprise-wide Optimal scope is not proven from one checklist.

**Checklist evidence:** **Static Application Security Testing / SDLC Security Capabilities:** “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.” **Related narrative:** “Sonarqube Scans each of the source code on every commit.”

**Manager walkthrough:** The checklist contains unusually strong evidence for NAC's CI/CD testing automation and regular scanning. CISA Optimal also implies comprehensive coverage across the intended enterprise scope, which needs confirmation using current runs and pipelines.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS reports SonarQube and Invicti scanning, supporting repeated application testing and working Advanced. Legacy STARS pre-release/CI/CD descriptions conflict with newer tool-onboarding notes; confirm triggers, gates and version coverage.

**Checklist evidence:** **Static Application Security Testing / Database Audit Logging, ISD Notes:** “STARS is being scanned through SonarQube.”

**Manager walkthrough:** Having security tools does not guarantee they gate every release. Separate Legacy STARS from 3.0 and distinguish source scanning, DAST scheduling and vulnerability scanning, especially where older narratives contradict more recent notes.

**Meeting question (Applications/Workloads):** Can DevOps/AppSec show actual SonarQube and Invicti scan runs for NAC, STARS Legacy and STARS 3.0, with the triggering pipelines and any release-blocking gates?

---

### 6. Visibility and Analytics

**What CISA requires:** Advanced automates application/workload profiling and security monitoring for most applications using heuristics and fills visibility gaps; Optimal continuously monitors all applications and dependencies with dynamic enterprise-wide coverage.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC forwards application/platform logs to Splunk and uses Azure monitoring, supporting automated workload visibility and working Advanced. Confirm application-profile heuristic detections and coverage of dependencies and APIs.

**Checklist evidence:** **Application Audit Logging / Database Audit Logging:** “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

**Manager walkthrough:** Splunk forwarding is evidence of centralized telemetry, not proof of application behavioral profiling. Ask which apps, APIs and dependencies are actually monitored and what analytic rules identify anomalous activity.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS logs application/Tomcat activity and uses Splunk and threat-hunting services, supporting centralized visibility and provisional Advanced. Verify automated application profiling and missing SQL/database event sources.

**Checklist evidence:** **Security Information Event Monitoring / Application Audit Logging, ISD Notes:** “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Manager walkthrough:** STARS has application telemetry and inherited SOC visibility, but we need to identify specific profile/health/security rules rather than inferring them from onboarding to Splunk.

**Meeting question (Applications/Workloads):** Which NAC and STARS workloads, APIs and dependencies have automated monitoring, heuristic anomaly alerts and correlated log analysis? Which STARS database or app events stay local?

---

### 7. Automation and Orchestration

**What CISA requires:** Advanced automatically adjusts application configurations in response to environmental and operational changes. Optimal continuously optimizes workload configuration for security and performance.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC uses Azure PaaS and CI/CD automation, supporting an automated workload delivery foundation and working Advanced. The actual CISA condition is automatic application reconfiguration when security or environment changes; demonstrate that trigger rather than using scan automation as a proxy.

**Checklist evidence:** **Static Application Security Testing / SDLC Security Capabilities:** “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.” **Note:** Automated testing is not evidence of automatic app reconfiguration.

**Manager walkthrough:** This is distinct from security testing. CISA is asking whether application settings change automatically in reaction to security or operational conditions. NAC CI/CD and cloud operations make Advanced a reasonable discussion baseline, but the team needs an actual trigger and response example.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS operations include application change processes, scanning and enterprise monitoring. Advanced is provisional: provide evidence of a configuration change triggered automatically by security or operational events; AVS hosting alone does not establish orchestration.

**Checklist evidence:** **PKI Management, implementation excerpt:** “the STARS information system is fully hosted at the DISC environment.” **Note:** Hosting alone is not application orchestration.

**Manager walkthrough:** DISC may provide infrastructure automation, but the function applies to workload configuration, not generic hosting. Request a demonstrated STARS application configuration workflow rather than merely citing DISC.

**Meeting question (Applications/Workloads):** Can either app automatically reconfigure itself based on risk, health or environment changes? Can DevOps/DISC show the triggering workflow, configuration change and audit record?

---

### 8. Governance

**What CISA requires:** Advanced implements tailored/tiered application policies with automation where possible across development/deployment. Optimal fully automates policies and updates them dynamically through CI/CD.

#### NAC | **<u>ADVANCED</u>**

**Excel-ready note**

> **ADVANCED**
>
> NAC has enterprise change control and CI/CD-automated security testing, supporting partial policy enforcement in development and working Advanced. Verify mandatory release gates, policy overrides and dependency controls before confirming Advanced breadth.

**Checklist evidence:** **Static Application Security Testing / SDLC Security Capabilities:** “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Manager walkthrough:** CISA governance means enforced development/deployment policies, not only written process documentation. NAC has automated scanning integrated in CI/CD, but verify which gates are mandatory, how exceptions are approved and whether policy updates are automatically applied.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses SSP/SDLC/CCB policies and application scanning, supporting structured release governance and working Advanced. Confirm automated security/deployment gates for Legacy and STARS 3.0; written procedures alone are not automated enforcement.

**Checklist evidence:** **Change Control Board, requirement excerpt:** “Application Teams are required to submit Change Requests” (**requirement only**). **Supporting reported implementation:** STARS Change Control Board was marked Fully Implemented and SDLC/CCB documentation is referenced.

**Manager walkthrough:** STARS has strong policy and formal change governance, but the checklist does not establish how those requirements are encoded as automated release gates. Confirm separately for Legacy and STARS 3.0.

**Meeting question (Applications/Workloads):** Which application development and release requirements are actually enforced automatically for NAC and STARS, including scan gates, approvals, dependency controls and exception handling?

---

## Applications/Workloads team-call checklist

- [ ] Which app authorization decisions use device posture, user risk, expiry or session context in NAC and STARS, beyond SSO/RBAC?
- [ ] Are NAC application/API routes, including APIM, protected by an enforcing WAF? Does STARS have a true WAF protecting OSA/ORA and other public apps?
- [ ] Which mission-critical NAC and STARS apps are available to authorized users over public HTTPS, partner or enterprise-private paths?
- [ ] Who can deploy NAC and STARS Legacy/3.0 into production, and which CI/CD environment gates and release approvals are mandatory?
- [ ] Can AppSec show recent SonarQube and Invicti scans, triggering pipelines, quality gates and coverage for all three app/version groups?
- [ ] Which workload/security profile detections and log sources are monitored by Splunk/Azure, and which app/database logs remain outside enterprise correlation?
- [ ] Does any app reconfigure automatically in response to security, performance or environmental changes, with an identifiable automated runbook?
- [ ] Which policies are automatically enforced in application CI/CD and how are security exceptions approved and recorded?

### Evidence owners

| Owner | Evidence to request |
|---|---|
| NAC/STARS app and IAM teams | Application inventory, authorization policy, access roles, approved sessions, mission-critical user paths |
| NAC Azure/network team | WAF/APIM enforcement and exemptions, ingress routing, actual application/API protection coverage |
| STARS DISC/CEC infrastructure | OSA/ORA public paths, WAF versus firewall coverage, managed production deployments |
| NAC DevOps and STARS Legacy/3.0 release engineering | Pipeline jobs, deployment privileges, release approvals and environment separation |
| ISD/AppSec | SonarQube, Invicti and Tenable scanning scope, current executions and mandatory gate rules |
| SOC/Splunk | Application health/security telemetry, heuristic rules, correlation and event source gaps |
| App governance/CCB | Required release policies, formal approvals, exceptions and audit trails |

**Next review after Applications/Workloads: Data**, to complete the five CISA pillars.

## Data pillar: detailed notes

> **Preliminary enterprise-aware working draft.** This is the fifth and final CISA pillar. It uses the same approach as the reviewed Identity, Devices, Networks and Applications/Workloads sections. Ratings are working best-fit judgments that credit documented application controls and applicable inherited Azure, DISC/CEC, ICAM, data-governance and SOC capabilities. An enterprise service offering is not proof that a particular data-protection feature is configured for NAC or STARS.

**Framework:** [CISA Zero Trust Maturity Model v2, Data (Table 6)](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf).

### Data maturity summary

| Function | NAC maturity | STARS maturity |
|---|---|---|
| Data Inventory Management | **Initial** | **Initial** |
| Data Categorization | **Initial** | **Initial** |
| Data Availability | **Advanced (provisional)** | **Advanced (provisional)** |
| Data Access | **Initial** | **Initial** |
| Data Encryption | **Advanced (provisional)** | **Initial** |
| Visibility and Analytics | **Advanced (provisional)** | **Initial** |
| Automation and Orchestration | **Advanced (provisional)** | **Advanced (provisional)** |
| Governance | **Advanced (provisional)** | **Advanced (provisional)** |

**Critical distinction:** Azure/SQL resource inventory does not demonstrate automated discovery of **data objects**. Splunk application/server logs do not automatically demonstrate **data-access analytics**. The checklists contain contradictory encryption statuses, and the presence of managed cloud or DISC backups does not establish database high availability or automated data lifecycle governance. Those are the most important validation dependencies.

---

### 1. Data Inventory Management

**What CISA requires:** Traditional identifies some data manually. Initial begins to automate inventory of most enterprise data across on-premises/cloud environments and introduces data-loss protection. Advanced requires automated enterprise-wide tracking of all applicable data plus label/attribute-based DLP. Optimal continuously inventories data and dynamically blocks likely exfiltration.

#### NAC | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> NAC tracks Azure database/storage resources, supporting the asset inventory foundation for Initial. Confirm automated **data-object** discovery and DLP across most data; resource inventory alone does not establish the defining data inventory criterion.

**Checklist evidence:** **Complete Inventory, implementation narrative:** “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Manager walkthrough:** CISA is measuring a data catalog and data-loss prevention, not simply a list of virtual machines, subscriptions, storage accounts or databases. NAC has automated platform-resource discovery through Azure, but we should check whether a data catalog, Purview or equivalent scans actual contents and whether DLP monitors their movement. Initial is a working bridge from the existing inventory to the higher data-specific requirement.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS documents SQL stores, PIA data elements and data flows on FNA AVS, supporting a known data inventory and working Initial. Confirm actual data-object discovery and DLP coverage; server/database lists are not data catalogs.

**Checklist evidence:** **Network Segmentation / Privacy Impact Assessment implementation excerpt:** “Data is stored in Microsoft SQL server (PII encrypted).” **Related source:** STARS SSP/PIA and data-flow documentation identify data stores and sensitive data elements.

**Manager walkthrough:** The STARS PIA, SQL Server and data-flow documentation establish that major data stores are known and can be described. DISC hosting adds infrastructure inventory, but that still differs from automated inventory of most data objects. Ask whether FNA or the provider operates a data discovery or DLP system that directly covers STARS.

**Meeting question (Data):** Do we have an enterprise data catalog or automatic data-discovery tool that scans NAC Azure databases/storage and STARS SQL/file data? Does it cover most actual data and identify sensitive content or potential exfiltration?

---

### 2. Data Categorization

**What CISA requires:** Traditional categorizes data in limited or ad hoc fashion. Initial has a defined data-labeling strategy with manual enforcement. Advanced automates some targeted, consistent tiered categorization/labeling with periodic review. Optimal automatically labels applicable data enterprise-wide using granular techniques.

#### NAC | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> NAC identifies PII and protection requirements, supporting a basic data-categorization foundation at Initial. Confirm a defined labeling taxonomy and manual application of labels; encryption of PII alone is not classification.

**Checklist evidence:** **PII Storage and Protection, implementation narrative:** “All PII on the Azure NAC subscription is fully protected and encrypted.”

**Manager walkthrough:** Identifying PII is not the same as applying a classification label to a data object. CISA Initial requires defined labels and manual enforcement. The NAC checklist establishes PII protection, so we are using Initial as an enterprise-policy baseline pending the classification schema and operational labeling evidence. Advanced would require consistent automated tiered labeling.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS's PIA identifies SSNs, DOB, names and business/financial information, supporting sensitive-data identification and working Initial. Confirm documented classification labels and their application; PIA categories are not proof of automated labeling.

**Checklist evidence:** **Privacy Impact Assessment, implementation excerpt:** “STARS collects the name, address, applicant's social security number, birth date” **Related source:** The STARS PIA identifies additional business and financial data categories.

**Manager walkthrough:** The STARS PIA is good evidence of what sensitive data exists and why it requires special handling. It is not proof that the system tags records and files as Public/Internal/Restricted or similar labels. Ask the agency's data governance owner which labels apply to STARS and how they are assigned and reviewed.

**Meeting question (Data):** What defined USDA/FNA classification labels and handling rules apply to NAC and STARS data? Are labels manually applied, automatically assigned, or not applied at the data-object level?

---

### 3. Data Availability

**What CISA requires:** Initial has some redundant/highly available data stores and off-site backups. Advanced primarily serves data from redundant/highly available stores and provides access to historical data. Optimal dynamically adapts data availability, including history, to user and entity needs.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC has Azure-managed data services and a geo-redundant backup requirement, supporting a provisional Advanced availability baseline. Verify configured high availability, actual backup/restore tests and historical access; a requirement is not evidence of deployment.

**Checklist evidence:** **Database Backup, requirement text:** “Geo-redundant backup should be enabled for PaaS database instances” (**requirement only; not a statement that NAC enabled it**).

**Manager walkthrough:** The model differentiates a backup from a highly available data store. NAC is Azure PaaS-hosted, which offers both, but the selected configuration matters. To defend Advanced, confirm which database/storage services use availability zones, geo-redundancy, failover and accessible historical records; a checklist requirement for backup is not implementation evidence.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS has documented contingency/backup processes, including historical DISC service references, supporting a resilience foundation and provisional Advanced. Verify current AVS database redundancy, failover, restorations and historical-data access; backups alone do not prove high availability.

**Checklist evidence:** **Contingency Plan, implementation narrative:** “FNS leverages services provided by DISC to conduct backups of user-level and system-level information”

**Manager walkthrough:** STARS has directly described backup/DR services through DISC, but that is not by itself proof of database-level high availability or historical access. The working Advanced score credits enterprise-managed continuity. Ask for SQL replication, failover and successful restore tests, then adjust the maturity if redundancy is not actually configured.

**Meeting question (Data):** Can we verify configured redundancy, automatic failover, backup retention, tested restores and historical-data access for NAC Azure data stores and STARS databases within DISC?

---

### 4. Data Access

**What CISA requires:** Traditional applies static data permissions. Initial begins automated data-access enforcement with least privilege. Advanced automatically considers identity, device risk, application, data category and time limits where applicable. Optimal uses dynamic just-in-time/just-enough data access with continuous permission review.

#### NAC | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> NAC limits database/storage exposure using enterprise IAM and private Azure connectivity, supporting restricted data access and working Initial. Verify automated least-privilege **data-plane** permissions; VNet isolation alone is not data authorization.

**Checklist evidence:** **Limiting Public Access, implementation narrative:** “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.” **Related checklist:** Enterprise SSO and Least Privilege for IAM; network privacy does not itself prove data-plane least privilege.

**Manager walkthrough:** This is about who can read, write, copy or share the data itself, not whether the application's VNet is private. NAC identity and private connectivity provide layered control, but CISA Initial specifically requires some automatic least-privilege data authorization. Verify actual database/storage IAM, service principals, managed identities and entitlement reviews rather than assuming the network boundary accomplishes it.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS restricts production SQL accounts and uses application RBAC with formal approvals, supporting basic need-based data access and working Initial. Confirm automatic data entitlement enforcement and review; device/time/data-category context for Advanced is not documented.

**Checklist evidence:** **Cloud Platform Hardening, implementation narrative:** “There are no end-user accounts on the Production STARS SQL Servers.” **Related implementation:** User roles are managed in FNS Common DB.

**Manager walkthrough:** STARS has explicit DB administrative restrictions and app roles, which are meaningful least-privilege safeguards. CISA Advanced goes beyond role assignment to automated conditions involving identity, device, data category, application and time. No such contextual decision is documented, making Initial the defensible starting point.

**Meeting question (Data):** Who can actually read/write NAC Azure databases and storage or STARS SQL data, including administrators and service accounts? Are permissions centrally enforced and time-limited or conditioned on user/device/data risk?

---

### 5. Data Encryption

**What CISA requires:** Initial protects all data in transit and data at rest where feasible while formalizing key management. Advanced protects virtually all applicable data at rest and in transit, rotates protected keys and begins adopting cryptographic agility. Optimal extends encryption in use where appropriate and enforces enterprise-wide least-privilege key governance and current algorithms.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC states that Azure databases/storage encrypt at rest and function/web traffic uses TLS 1.2, supporting widespread encryption and working Advanced. Reconcile the Planned at-rest status; verify internal paths, key rotation and crypto agility before confirming Advanced.

**Checklist evidence:** **Encryption at Rest, implementation narrative:** “All databases and storage accounts were confirmed to be configured for encryption at rest.” **Status caveat:** This same row was marked Planned. **Encryption in Transit:** “all function apps and web applications are configured for both HTTPS using TLS 1.2”

**Manager walkthrough:** Managed Azure service encryption at rest and TLS in transit are strong evidence. CISA Advanced requires extensive coverage plus secure key handling/rotation and some crypto agility. Review real settings, internal connections and key management, especially because the status column and implementation paragraph conflict. A configured resource may be encrypted even if a checklist row is incomplete, but it must be verified rather than presumed.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS reports PII encryption and protected transport, supporting Initial. Its checklist simultaneously records at-rest encryption N/A and transit encryption Partial, including AJP/8009; resolve these conflicts before considering Advanced.

**Checklist evidence:** **PII Storage and Protection, implementation narrative:** “All PII data is encrypted at rest and in transit.” **Status caveat:** Dedicated Encryption at Rest was marked Not Applicable and Encryption in Transit was Partially Implemented.

**Manager walkthrough:** STARS encryption statements support protecting sensitive data, but the three contradictory indications cannot all be silently treated as fully implemented. Ask which database, backup, file and internal application connections are encrypted, including AJP, and how encryption keys are stored/rotated. Initial is retained until this scope is clear.

**Meeting question (Data):** Can NAC's Azure team confirm at-rest encryption for every database/storage resource, internal transit encryption and managed key rotation, and explain the Planned status? Can STARS/DISC reconcile N/A at rest, Partial in transit and internal AJP/8009?

---

### 6. Visibility and Analytics

**What CISA requires:** Initial gathers some data-related visibility from inventory, categorization, encryption and access attempts with limited automated correlation. Advanced has more comprehensive enterprise-wide data visibility, automated analysis/correlation and begins predictive analytics. Optimal sees the entire data lifecycle with robust predictive analytics and continuous posture assessment.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC forwards logs to Splunk for real-time analysis, supporting automated security monitoring and working Advanced. To confirm a **data** visibility level, verify database access/usage logs and classification-aware analysis, not just app/platform events.

**Checklist evidence:** **Application Audit Logging / Database Audit Logging, implementation narrative:** “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

**Manager walkthrough:** The distinction from previous pillars is that this row concerns the data itself: inventories, categories, reads/writes, sharing, encryption and usage anomalies. NAC's real-time Splunk monitoring is a strong platform signal, but it cannot alone establish data lifecycle or predictive analytics. Retain the team's Advanced baseline provisionally and look for actual data-access audit detections and correlations.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS has SQL/application logging with some Splunk forwarding, supporting basic data monitoring and Initial. Detailed database events reportedly remain local; demonstrate complete data-access telemetry and correlation to support Advanced.

**Checklist evidence:** **Security Information Event Monitoring / Application Audit Logging, ISD Notes:** “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.” **Related Database Security narrative:** Some detailed database activities remain locally logged and are not fully forwarded/reviewed.

**Manager walkthrough:** STARS clearly has some logging and central monitoring, but the checklist itself highlights detailed database audit gaps. Initial is a useful baseline; advancing the rating requires knowing which SQL access and data-use events are collected, correlated and reviewed by the SOC.

**Meeting question (Data):** Which NAC and STARS database/storage data-access and usage logs reach Splunk? Are read/write/export events, suspicious data movement and classification-sensitive activity automatically analyzed? Which STARS SQL events stay local?

---

### 7. Automation and Orchestration

**What CISA requires:** Initial automates some data lifecycle/security policies. Advanced primarily automates lifecycle and security policy controls for most enterprise data in a consistent tiered manner, including access, encryption, backup, classification and retention. Optimal automates those controls as fully as possible for all applicable enterprise data.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC uses Azure-managed encryption, monitoring and configurable backups, supporting an automated data-protection foundation and provisional Advanced. Verify automated retention, labeling, DLP, access review and recovery across most data; managed hosting alone does not meet the lifecycle requirement.

**Checklist evidence:** **Encryption at Rest, implementation narrative:** “All databases and storage accounts were confirmed to be configured for encryption at rest.” **Related checklist:** Application/Platform Audit Logging describes forwarding to Splunk; encryption is not proof of complete lifecycle orchestration.

**Manager walkthrough:** CISA Advanced is broader than managed encryption or automated backups. It asks whether most data-lifecycle policies are primarily automated. NAC's managed Azure platform makes that plausible as a working score, but current data classification, DLP, retention and automated access/recovery policy evidence should decide whether Advanced holds.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS has documented backup, security monitoring and database administration, with some historical DISC common services. These support a provisional Advanced operations baseline; demonstrate automated data retention, classification, DLP, access review and disposal across most applicable data.

**Checklist evidence:** **Contingency Plan, implementation narrative:** “FNS leverages services provided by DISC to conduct backups of user-level and system-level information” **Caveat:** The quote establishes inherited backups, not enterprise-wide data policy automation.

**Manager walkthrough:** DISC hosting and backup processes are inherited capabilities, but they do not automatically imply that STARS data is classified, retained, access-reviewed or sanitized by automated policy. The owner should identify specific scheduled/policy-triggered controls beyond backups and host management.

**Meeting question (Data):** Which NAC Azure and STARS DISC/FNA data lifecycle policies are automatic, including backup, retention, classification, DLP, access review and secure deletion? What percent of applicable data is actually covered?

---

### 8. Governance

**What CISA requires:** Initial defines high-level enterprise data policies but implements them in segmented/manual ways. Advanced begins integrating data lifecycle governance and policy enforcement across the enterprise with more unified definitions. Optimal unifies and dynamically enforces policy across most applicable data lifecycle functions.

#### NAC | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> NAC follows enterprise SSP/privacy controls and cloud encryption/access requirements, supporting coordinated data governance and working Advanced. Verify unified lifecycle policy enforcement for classification, retention, sharing and disposal; encryption alone is not governance.

**Checklist evidence:** **PII Storage and Protection, implementation narrative:** “All PII on the Azure NAC subscription is fully protected and encrypted.”

**Manager walkthrough:** Formal policies alone support Initial; Advanced specifically calls for increasingly integrated data-lifecycle governance across the enterprise. NAC's central Azure controls and federal security framework support that direction, but we should confirm consistent definitions and enforcement for data classification, retention, backups, access and disposal rather than treating encryption as the entire governance program.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS FNA AVS follows PIA, SSP, access, audit and contingency requirements, supporting coordinated enterprise data governance and working Advanced. Verify consistent enforcement of classification, retention, access and disposal across AVS and any applicable shared services.

**Checklist evidence:** **PII Storage and Protection, implementation narrative:** “All PII data is encrypted at rest and in transit.” **Related sources:** STARS PIA, SSP, Access Control SOP, Audit and Accountability SOP and Contingency Plan.

**Manager walkthrough:** STARS has extensive privacy, access and recovery documentation and a shared hosting provider, allowing an integrated enterprise governance model. The missing proof is how those requirements are consistently implemented between the application, database, DISC and FNA/USDA policy layers. Advanced remains a working best-fit placement until that integration is demonstrated.

**Meeting question (Data):** Do NAC and STARS follow the same enterprise-defined data classification, access, retention, backup, disposal and DLP rules across application, Azure/DISC and agency policy owners? Who validates and enforces them?

---

## Data team-call checklist

Use these eight questions to finalize the Data maturity levels. For each answer, record **owner, affected data stores/classes, live mechanism, last validation date and any exception**. A security checklist marking a control as fully implemented does not automatically prove the separate CISA maturity characteristic.

- [ ] Do NAC and STARS have actual automated data-object inventories/catalogs and data-loss prevention coverage, or only server/storage inventories?
- [ ] Which official enterprise data categories, labels and handling requirements apply to these systems, and are labels manually or automatically enforced?
- [ ] Can we verify NAC and STARS data store redundancy, backup configuration, historical access and restoration/failover test results?
- [ ] Which identities can read, write or export NAC and STARS data, and are database/storage access privileges enforced automatically, least-privilege and time-bound?
- [ ] Can Azure and DISC reconcile NAC's Planned Encryption at Rest status and STARS's N/A at rest/Partial in transit status, including key rotation and internal connections?
- [ ] Which database/storage read, write, query, export and access events reach Splunk, and which STARS SQL events remain local?
- [ ] Which data lifecycle controls are actually automated for backup, classification, retention, access review, DLP, disposal and recovery?
- [ ] Who owns the integrated enterprise data governance policies and can show that NAC and STARS implement them consistently?

### Data evidence owners

| Control owner | Evidence to request |
|---|---|
| NAC Azure database/storage team | Full Azure SQL/storage inventory, encryption settings, actual backup/replication, restore tests, data-plane roles, diagnostic/audit settings |
| STARS DBA / DISC database services | SQL and file-store inventory, encryption/transport configuration including AJP, HA/recovery design, backup logs, SQL auditing and database-local events |
| USDA/FNA data governance and privacy | Data classification taxonomy, labels, handling procedures, PIA, retention rules, discovery/catalog and DLP policies |
| Enterprise ICAM and application owners | Data-access entitlements, identity/device/context-based authorization, account and role reviews, privileged database operations |
| SOC / Splunk | Storage/database access-event forwarding, alerts, correlations, suspicious export/exfiltration signals, sources not in the SIEM |
| Infrastructure/continuity and compliance | Restore drills, RPO/RTO, offsite retention, access to historical data, policy exceptions and automated controls over the data lifecycle |

### Final five-pillar review priorities

1. **Reconcile inconsistent checklist statuses:** NAC Encryption at Rest Planned versus its implementation narrative; STARS Encryption at Rest Not Applicable versus PII encryption narrative, and Encryption in Transit Partially Implemented.
2. **Separate application and enterprise evidence:** explicitly identify when ICAM, Azure or DISC is the implementing control owner, and do not assign Advanced or Optimal merely because a provider could offer a capability.
3. **Distinguish system/resource visibility from data visibility:** asset inventories, antivirus agents and generic Splunk event streams do not establish comprehensive classification-aware data inventory or data-lifecycle analytics.
4. **Retain provisional ratings for working discussion only:** verify the defining words of the CISA row such as all, automated, dynamically, continuous and enterprise-wide before treating the score as final.
5. **Update the maturity workbook after the call:** record which ratings were validated, revised or deferred and link to the supporting checklist line, configuration or provider statement.

**All five pillars are now represented in this Markdown assessment.** The next step is to validate the open questions with enterprise control owners and transfer the supported maturity levels and Excel-ready notes into the workbook.

## Checklist provenance and limits

The quoted excerpts have been transcribed from the NAC and STARS security engineering checklist material reviewed in this conversation. Some source narratives describe **checklist requirements** or **reported configurations**, which have not been independently tested against current production settings. The notes about phishing-resistant ICAM/eAuthentication, CISO VPN, and CCB came from the working-session annotations and are **not attributed to checklist quotations unless the excerpt explicitly supports them**.

**Do not turn provisional ratings into final attestations until the defining CISA behavior and the scope of inherited enterprise controls are confirmed.** The draft distinguishes missing confirmation from an absent security control.

## Next review

**Next step: Review all five pillars with Mike and the enterprise control owners, validate the targeted questions, and transfer the supported ratings and notes into the assessment workbook.**
