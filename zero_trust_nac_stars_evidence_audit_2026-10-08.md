# NAC and STARS | Zero Trust Maturity Evidence Review

> **Manager discussion draft | 8 October 2026 | CISA Zero Trust Maturity Model v2**

**Purpose.** Provide defensible NAC and STARS maturity placements using only specific documented capabilities. Each function contains an exact excerpt from the underlying security-engineering checklist, structured audit reasoning, an Excel-ready note, and a separate plain-language walkthrough for the review call.

**Primary reference:** [CISA Zero Trust Maturity Model v2, Tables 2-6](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf). Source excerpts come from the **NAC Preprod & Prod - ISD Security Engineering Checklist (2026-09-29)** and the **STARS - Security Requirements** worksheet. Excerpts are short to preserve legibility. They reproduce checklist implementation or notes text unless explicitly labeled *requirement only*. They do not independently verify live configuration.

## Quick navigation

- [Identity](#identity)
- [Devices](#devices)
- [Networks](#networks)
- [Applications and Workloads](#applications-and-workloads)
- [Data](#data)
- [Team-call questions](#team-call-questions)

## Rating rules

- **Traditional, Initial, Advanced, Optimal** are the CISA levels. **Unknown** is a working *evidence status* used when the specific CISA behavior has not been established. It is not a fifth level and does not mean failure.
- Credit an inherited control only when its implementing provider and applicability are documented. Do not assume that Azure, DISC or ICAM automatically provides every feature the product could support.
- A checklist status such as *Fully Implemented* does not by itself establish an Advanced or Optimal CISA level. Evaluate the behavior in the corresponding CISA definition.
- An asserted control is documented evidence, not proof that the service remains active today. Separate a reported mechanism from a tenant or provider verification.
- **No guesswork:** When a function's CISA characteristic is not evidenced, record that limitation and the exact confirmation needed. Unknown should never be converted to Traditional merely to fill the workbook.
- The **Excel note** is deliberately factual and ready to paste into the system's notes column. **Walkthrough** is your explanation for Mike, not intended for Excel.

## What changed since the previous draft

The previous Devices discussion sometimes inferred Advanced or Optimal from cloud hosting or product availability. Those assumptions have been removed. Identity and Devices now receive a working stage where the described checklist behavior supports that stage. The other three pillars retain Unknown when the distinctive CISA behavior is not covered by the available evidence. In particular, NAC Device Resource Access remains **Unknown** until device signals used in authorization are shown; PaaS hosting does not establish that control.

## At-a-glance maturity matrix

| Pillar | Function | NAC | STARS |
|---|---|---|---|
| Identity | Authentication | **Initial** | **Initial** |
| Identity | Identity Stores | **Advanced** | **Unknown** |
| Identity | Risk Assessments | **Unknown** | **Unknown** |
| Identity | Access Management | **Unknown** | **Unknown** |
| Identity | Visibility and Analytics | **Initial** | **Initial** |
| Identity | Automation and Orchestration | **Unknown** | **Unknown** |
| Identity | Governance | **Initial** | **Initial** |
| Devices | Policy Enforcement and Compliance Monitoring | **Initial** | **Initial** |
| Devices | Asset and Supply Chain Risk Management | **Initial** | **Initial** |
| Devices | Resource Access | **Unknown** | **Unknown** |
| Devices | Device Threat Protection | **Initial** | **Initial** |
| Devices | Visibility and Analytics | **Initial** | **Initial** |
| Devices | Automation and Orchestration | **Unknown** | **Unknown** |
| Devices | Governance | **Initial** | **Initial** |
| Networks | Network Segmentation | **Initial** | **Initial** |
| Networks | Network Traffic Management | **Unknown** | **Unknown** |
| Networks | Traffic Encryption | **Initial** | **Initial** |
| Networks | Network Resilience | **Unknown** | **Initial** |
| Networks | Visibility and Analytics | **Unknown** | **Initial** |
| Networks | Automation and Orchestration | **Unknown** | **Unknown** |
| Networks | Governance | **Initial** | **Initial** |
| Applications and Workloads | Application Access | **Unknown** | **Unknown** |
| Applications and Workloads | Application Threat Protections | **Initial** | **Initial** |
| Applications and Workloads | Accessible Applications | **Unknown** | **Initial** |
| Applications and Workloads | Secure Application Development and Deployment Workflow | **Initial** | **Unknown** |
| Applications and Workloads | Application Security Testing | **Advanced** | **Unknown** |
| Applications and Workloads | Visibility and Analytics | **Unknown** | **Unknown** |
| Applications and Workloads | Automation and Orchestration | **Unknown** | **Unknown** |
| Applications and Workloads | Governance | **Unknown** | **Unknown** |
| Data | Data Inventory Management | **Unknown** | **Traditional** |
| Data | Data Categorization | **Unknown** | **Traditional** |
| Data | Data Availability | **Unknown** | **Initial** |
| Data | Data Access | **Unknown** | **Unknown** |
| Data | Data Encryption | **Initial** | **Unknown** |
| Data | Visibility and Analytics | **Unknown** | **Unknown** |
| Data | Automation and Orchestration | **Unknown** | **Unknown** |
| Data | Governance | **Initial** | **Initial** |

## Pillar-by-pillar review

## Identity

### Authentication

**What CISA is asking:** whether all applicable users and service identities have phishing-resistant MFA, and whether the identity is revalidated after sign-in.

#### NAC | **<u>INITIAL</u>**

- **Found:** The NAC checklist's SSO for Cloud Access and MFA entries describe Azure AD/CEC eAuthentication integration and PIV-based access.
- **Decision:** MFA is described, but the record does not establish phishing-resistant MFA for every identity population or continuous validation.
- **Need:** Confirm production sign-in methods, exceptions, external users, and service identities with ICAM.
- **Source (direct checklist excerpt):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> Authentication for NAC is described as inherited from Azure AD and CEC/eAuth with SSO through PIV cards. The checklist does not establish phishing-resistant MFA for every applicable user or continuous revalidation of identity.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether all applicable users and service identities have phishing-resistant MFA, and whether the identity is revalidated after sign-in. The checklist describes the NAC checklist's SSO for Cloud Access and MFA entries describe Azure AD/CEC eAuthentication integration and PIV-based access. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. MFA is described, but the record does not establish phishing-resistant MFA for every identity population or continuous validation. Next, confirm production sign-in methods, exceptions, external users, and service identities with ICAM.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes EAD, USDA eAuthentication, PIV/LincPass, and a temporary username/password route for users awaiting LincPass.
- **Decision:** Multiple enterprise methods are documented, but universal phishing-resistant MFA and continuous revalidation are not established.
- **Need:** Obtain an ICAM mapping of each user population and its enforced authenticator.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “Identification and authentication for STARS is implemented by the USDA Client Experience Center (CEC) Enterprise Active Directory (EAD).”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS authentication is described through CEC EAD and USDA eAuthentication, including PIV/LincPass and a username/password path for certain users. Authentication strength across every user population and ongoing identity validation are not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether all applicable users and service identities have phishing-resistant MFA, and whether the identity is revalidated after sign-in. The STARS checklist reports STARS describes EAD, USDA eAuthentication, PIV/LincPass, and a temporary username/password route for users awaiting LincPass. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Multiple enterprise methods are documented, but universal phishing-resistant MFA and continuous revalidation are not established. Next, obtain an ICAM mapping of each user population and its enforced authenticator.

</details>

### Identity Stores

**What CISA is asking:** which directories and local credential stores exist, and how identities are consolidated and reconciled.

#### NAC | **<u>ADVANCED</u>**

- **Found:** NAC authentication is federated through enterprise Azure AD and CEC/eAuth as described in the checklist. The remaining local/service identity inventory is not documented.
- **Decision:** The federated Azure AD and CEC/eAuth arrangement is evidence of initial secure integration across enterprise identity services, aligning with CISA's Advanced 'begins to integrate' direction. Universal integration of all application, SQL, service and administrative identities is not established, so Optimal is not supported.
- **Need:** Inventory human, application, service, and database identities; confirm identity authority and synchronization.
- **Source (direct checklist excerpt):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready notes**

> <strong><u>ADVANCED</u></strong>
>
> NAC authentication is described as integrated with Azure AD and CEC/eAuth through enterprise SSO. This supports integration of hosted and enterprise identity services; the existence and handling of local application, database and service-account stores remain to be verified.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures which directories and local credential stores exist, and how identities are consolidated and reconciled. NAC uses federated Azure AD and CEC/eAuth authentication through SSO. This demonstrates integration between enterprise identity services and aligns with the Advanced progression toward consolidated identity stores. The checklist does not show whether local, SQL, service or administrative identities are integrated, so Optimal cannot be supported. Next, inventory human, application, service, and database identities; confirm identity authority and synchronization.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS authenticates through EAD/eAuthentication/ICAM and maintains application roles in the FNS Common DB.
- **Decision:** No defendable level established yet. An application role table is not automatically an independent credential store. Linux, SQL, service, and local account stores remain unverified.
- **Need:** Ask DISC and the application team which local accounts and authoritative stores exist and how they synchronize.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS authenticates through enterprise EAD/eAuthentication and stores authorization roles in FNS Common DB. The checklist does not establish whether remaining local Linux, SQL and service identities are fully integrated or synchronized.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures which directories and local credential stores exist, and how identities are consolidated and reconciled. The STARS checklist reports STARS authenticates through EAD/eAuthentication/ICAM and maintains application roles in the FNS Common DB. It does not yet establish the specific stage behavior. An application role table is not automatically an independent credential store. Linux, SQL, service, and local account stores remain unverified. Next, ask DISC and the application team which local accounts and authoritative stores exist and how they synchronize.

</details>

### Risk Assessments

**What CISA is asking:** whether identity risk is determined manually, by automated signals, or continuously and whether it changes access.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC references a digital identity crosswalk and IAL/AAL determination in Identity Risk Profile.
- **Decision:** No defendable level established yet. Identity assurance documentation is not evidence of automated identity-risk scoring or dynamic risk-based access decisions.
- **Need:** Obtain risk policy configuration, sign-in/user-risk detections, and enforcement evidence from ICAM/Entra.
- **Source (direct checklist excerpt):** *Identity Risk Profile / Attribute Visibility/Analytics* : “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> The NAC EA crosswalk documents identity assurance levels and evaluation. The checklist does not show automated identity-risk scoring or a dynamic decision based on user risk.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether identity risk is determined manually, by automated signals, or continuously and whether it changes access. The NAC checklist reports NAC references a digital identity crosswalk and IAL/AAL determination in Identity Risk Profile. It does not yet establish the specific stage behavior. Identity assurance documentation is not evidence of automated identity-risk scoring or dynamic risk-based access decisions. Next, obtain risk policy configuration, sign-in/user-risk detections, and enforcement evidence from ICAM/Entra.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS documents IAL2/AAL2 and inherited ICAM identity proofing requirements.
- **Decision:** No defendable level established yet. IAL/AAL measures identity assurance, not the CISA function's automated, dynamic or continuous identity-risk analysis.
- **Need:** Ask ICAM whether STARS access consumes user/sign-in risk and what action follows a risk event.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS documents inherited ICAM identity controls and IAL2/AAL2 assurance requirements. Identity assurance alone does not establish automated or continuous identity risk analysis.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether identity risk is determined manually, by automated signals, or continuously and whether it changes access. The STARS checklist reports STARS documents IAL2/AAL2 and inherited ICAM identity proofing requirements. It does not yet establish the specific stage behavior. IAL/AAL measures identity assurance, not the CISA function's automated, dynamic or continuous identity-risk analysis. Next, ask ICAM whether STARS access consumes user/sign-in risk and what action follows a risk event.

</details>

### Access Management

**What CISA is asking:** whether privileged or need-based access is approved per session, reviewed automatically, time-limited, or provisioned JIT/JEA.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC's checklist describes SSO/PIV and says application access will be tested against AC controls.
- **Decision:** No defendable level established yet. Neither session-based privileged authorization nor automated request expiry/review is documented. SSO alone cannot establish the CISA Initial or Advanced access-management criteria.
- **Need:** Review actual role assignments, approval records, expiration, PIM/JIT, and access-review workflows.
- **Source (direct checklist excerpt):** *Least Privilege for IAM* : “NAC application access will be tested as part of the assessment AC controls.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC SSO and application access-control testing are documented. The actual privileged approval, session-based access, privilege expiry and periodic entitlement review workflow is not described.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether privileged or need-based access is approved per session, reviewed automatically, time-limited, or provisioned JIT/JEA. The NAC checklist reports NAC's checklist describes SSO/PIV and says application access will be tested against AC controls. It does not yet establish the specific stage behavior. Neither session-based privileged authorization nor automated request expiry/review is documented. SSO alone cannot establish the CISA Initial or Advanced access-management criteria. Next, review actual role assignments, approval records, expiration, PIM/JIT, and access-review workflows.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS stores application roles in FNS Common DB and requires FNS-574 approval for certain SQL/administrator access.
- **Decision:** No defendable level established yet. Need-based authorization exists, but the checklist does not show automatic request expiry/review or session-based privileged access tailored to actions.
- **Need:** Ask the access owner for approval, expiry, access-review, and privileged-session evidence.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “Only Database Administrators (DBAs) and support personnel can have an account on the SQL Server.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS uses application roles stored in the FNS Common DB and limits SQL server accounts to approved DBAs/support personnel. The checklist does not establish automatic expiry/review or session-level privileges.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether privileged or need-based access is approved per session, reviewed automatically, time-limited, or provisioned JIT/JEA. The STARS checklist reports STARS stores application roles in FNS Common DB and requires FNS-574 approval for certain SQL/administrator access. It does not yet establish the specific stage behavior. Need-based authorization exists, but the checklist does not show automatic request expiry/review or session-based privileged access tailored to actions. Next, ask the access owner for approval, expiry, access-review, and privileged-session evidence.

</details>

### Visibility and Analytics

**What CISA is asking:** whether identity-event logs are collected, analyzed, correlated and used to identify behavior anomalies.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC says platform and application logs are forwarded to Splunk and monitored.
- **Decision:** Central logging is not proof that identity-event types are correlated or that automated user/entity activity analysis is performed.
- **Need:** Identify exact Entra sign-in/audit sources in Splunk, analytics rules, and analyst review cadence.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring* : “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC reports forwarding production logs to Splunk for real-time analysis. Specific identity event coverage, correlation between user/entity event types and behavior analytics require confirmation.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether identity-event logs are collected, analyzed, correlated and used to identify behavior anomalies. The NAC checklist reports NAC says platform and application logs are forwarded to Splunk and monitored. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Central logging is not proof that identity-event types are correlated or that automated user/entity activity analysis is performed. Next, identify exact Entra sign-in/audit sources in Splunk, analytics rules, and analyst review cadence.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes relevant audit logs, Splunk forwarding, and recurring reviews of application/security events.
- **Decision:** Routine review is documented and some central analysis is available; automated cross-identity correlation needed for Advanced is not established.
- **Need:** Validate which identity and privileged-login events reach Splunk and whether identity correlations run.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “All user activity is logged.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS reports logging user activity and enterprise Splunk monitoring. Automated correlation of identity activity across sources or behavior-based detection is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether identity-event logs are collected, analyzed, correlated and used to identify behavior anomalies. The STARS checklist reports STARS describes relevant audit logs, Splunk forwarding, and recurring reviews of application/security events. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Routine review is documented and some central analysis is available; automated cross-identity correlation needed for Advanced is not established. Next, validate which identity and privileged-login events reach Splunk and whether identity correlations run.

</details>

### Automation and Orchestration

**What CISA is asking:** what parts of joiner/mover/leaver and privileged/service identity changes are automated across systems.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC inherits authentication enforcement through enterprise SSO, and an Automated Access Revocation requirement is listed.
- **Decision:** No defendable level established yet. Automatic login enforcement does not prove orchestration of the identity lifecycle. Provisioning, privilege changes, and deprovisioning are not traced end to end.
- **Need:** Request provisioning/deprovisioning evidence, automatic role removal, service-identity lifecycle and privileged identity workflows.
- **Source (direct checklist excerpt):** *Automated Access Revocation* : “Deprecated accounts are not currently present on the system. NAC is responsible for managing NAC team members.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC identifies responsibilities for deactivated accounts and enterprise identity authentication. Automated end-to-end user, service and privileged identity provisioning and deprovisioning are not described.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures what parts of joiner/mover/leaver and privileged/service identity changes are automated across systems. The NAC checklist reports NAC inherits authentication enforcement through enterprise SSO, and an Automated Access Revocation requirement is listed. It does not yet establish the specific stage behavior. Automatic login enforcement does not prove orchestration of the identity lifecycle. Provisioning, privilege changes, and deprovisioning are not traced end to end. Next, request provisioning/deprovisioning evidence, automatic role removal, service-identity lifecycle and privileged identity workflows.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS states enterprise EAD account controls integrate with USDA HR and can automatically disable accounts at termination.
- **Decision:** No defendable level established yet. One automated disablement event does not establish orchestration of all identities across environments or privileged/nonprivileged identity handling.
- **Need:** Check whether HR disablement removes STARS roles and SQL/service access automatically and when.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS describes enterprise ICAM inheritance and HR-driven account disablement. The checklist does not demonstrate automated removal of all STARS roles and privileged/service identities.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures what parts of joiner/mover/leaver and privileged/service identity changes are automated across systems. The STARS checklist reports STARS states enterprise EAD account controls integrate with USDA HR and can automatically disable accounts at termination. It does not yet establish the specific stage behavior. One automated disablement event does not establish orchestration of all identities across environments or privileged/nonprivileged identity handling. Next, check whether HR disablement removes STARS roles and SQL/service access automatically and when.

</details>

### Governance

**What CISA is asking:** whether identity policy is formally defined, periodically refreshed and automatically enforced across the enterprise.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC cites Azure AD/SSO and documented NAC SSP/CM Plan/access-control requirements.
- **Decision:** Identity policy foundations are documented; automated enterprise-wide periodic policy updates and dynamic enforcement are not shown.
- **Need:** Request governing IAM policies and dated evidence of review, exception management, and update automation.
- **Source (direct checklist excerpt):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC documents centrally managed enterprise authentication and access-control requirements. The checklist does not demonstrate periodically automated enterprise-wide identity policy refresh and enforcement.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether identity policy is formally defined, periodically refreshed and automatically enforced across the enterprise. The NAC checklist reports NAC cites Azure AD/SSO and documented NAC SSP/CM Plan/access-control requirements. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Identity policy foundations are documented; automated enterprise-wide periodic policy updates and dynamic enforcement are not shown. Next, request governing IAM policies and dated evidence of review, exception management, and update automation.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS has an Access Control SOP, Digital Identity Assessment Forms, roles, least privilege narratives, and FNS-574 approval.
- **Decision:** These support defined identity policies. Periodic automated policy updates or fully continuous identity governance remain unverified.
- **Need:** Check review dates, enforcement scope and central ICAM governance automation.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “submitting FNS-574 Form and approved by the FNS Authorizing Official”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS documents enterprise EAD/ICAM controls, application roles and approval requirements for database administrators. Automated and continuously updated identity governance is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether identity policy is formally defined, periodically refreshed and automatically enforced across the enterprise. The STARS checklist indicates STARS has an Access Control SOP, Digital Identity Assessment Forms, roles, least privilege narratives, and FNS-574 approval. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. These support defined identity policies. Periodic automated policy updates or fully continuous identity governance remain unverified. Next, check review dates, enforcement scope and central ICAM governance automation.

</details>

## Devices

### Policy Enforcement and Compliance Monitoring

**What CISA is asking:** whether verified device or virtual-asset compliance is used at access time and enforced during the full lifecycle.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC is Azure PaaS; the checklist reports Defender findings and some unhealthy cloud configurations.
- **Decision:** PaaS removes some host responsibilities, but the CISA requirement concerns continuously verified asset characteristics and enforcement across the applicable lifecycle. Product presence does not establish that.
- **Need:** In Azure, review Policy assignments/compliance, Defender recommendations, remediation tasks, exceptions, and resource coverage.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC's Azure PaaS assets are subject to Defender security posture assessment, and the checklist identifies unhealthy configuration findings requiring remediation or documented deviations. Full-lifecycle automated compliance enforcement is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether verified device or virtual-asset compliance is used at access time and enforced during the full lifecycle. The NAC checklist reports NAC is Azure PaaS; the checklist reports Defender findings and some unhealthy cloud configurations. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. PaaS removes some host responsibilities, but the CISA requirement concerns continuously verified asset characteristics and enforcement across the applicable lifecycle. Product presence does not establish that. Next, in Azure, review Policy assignments/compliance, Defender recommendations, remediation tasks, exceptions, and resource coverage.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS documents centrally updated antivirus, host baselines, Tanium, Tenable scanning, and CEC/DISC patch responsibilities.
- **Decision:** These are real controls, but continuous verified compliance and automated approval, installation, or remediation for most assets are not established.
- **Need:** DISC/CEC should provide policy compliance reports, patch coverage and exceptions, and host enrollment lists.
- **Source (direct checklist excerpt):** *VM/Server Hardening* : “virus definitions are automatically updated daily using a centrally managed update server.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS has documented centrally updated antivirus, host baselines and enterprise patch-management responsibilities. The record does not establish verified compliance enforcement for all assets throughout their lifecycle.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether verified device or virtual-asset compliance is used at access time and enforced during the full lifecycle. The STARS checklist reports STARS documents centrally updated antivirus, host baselines, Tanium, Tenable scanning, and CEC/DISC patch responsibilities. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. These are real controls, but continuous verified compliance and automated approval, installation, or remediation for most assets are not established. Next, dISC/CEC should provide policy compliance reports, patch coverage and exceptions, and host enrollment lists.

</details>

### Asset and Supply Chain Risk Management

**What CISA is asking:** whether physical and virtual asset inventory is joined to vendor, acquisition, baseline and third-party supply-chain risk assessment.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC inventory is documented in the Azure subscription, SSP, and CM Plan.
- **Decision:** Cloud resource inventory alone does not demonstrate supply-chain security policies, vendor verification, third-party assessments, and baseline requirements of Initial or Advanced.
- **Need:** Review component inventory/SBOM, procurement/vendor assessment, third-party service approvals and risk controls.
- **Source (direct checklist excerpt):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC tracks PaaS resources within the Azure subscription and documents inventory in the SSP and CM Plan. Its controlled federal/cloud service environment supports baseline asset governance; comprehensive automated supplier and acquisition risk coverage is unverified.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether physical and virtual asset inventory is joined to vendor, acquisition, baseline and third-party supply-chain risk assessment. The NAC checklist reports NAC inventory is documented in the Azure subscription, SSP, and CM Plan. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Cloud resource inventory alone does not demonstrate supply-chain security policies, vendor verification, third-party assessments, and baseline requirements of Initial or Advanced. Next, review component inventory/SBOM, procurement/vendor assessment, third-party service approvals and risk controls.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS has hardware/software inventories, vulnerability scans, and vendor/end-of-life monitoring.
- **Decision:** These establish asset awareness, not the CISA supply-chain controls across acquisition, vendors, and third-party lifecycle.
- **Need:** Ask enterprise SCRM/procurement owner for applicable vendor and acquisition evidence.
- **Source (direct checklist excerpt):** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS documents infrastructure inventories and enterprise configuration baselines with supplier/end-of-life review and security scanning. Automated cross-vendor supply-chain risk assessment is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether physical and virtual asset inventory is joined to vendor, acquisition, baseline and third-party supply-chain risk assessment. The STARS checklist reports STARS has hardware/software inventories, vulnerability scans, and vendor/end-of-life monitoring. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. These establish asset awareness, not the CISA supply-chain controls across acquisition, vendors, and third-party lifecycle. Next, ask enterprise SCRM/procurement owner for applicable vendor and acquisition evidence.

</details>

### Resource Access

**What CISA is asking:** whether devices report access-time attributes, those attributes are verified, and live device risk affects allow or deny.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC's Device Posture-Based Access entry says no client devices are deployed within the NAC environment.
- **Decision:** No defendable level established yet. That does not answer whether devices accessing NAC must report or prove device characteristics, or whether real-time device risk affects resource access. Prior Optimal was unsupported.
- **Need:** ICAM/Entra: inspect NAC Conditional Access policy targeting, device filters/compliance grants, risk rules, and sign-in results.
- **Source (direct checklist excerpt):** *Device Posture-Based Access* : “No client devices are deployed in the environment.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> The NAC checklist reports that no client devices are deployed within the NAC environment. It does not show whether accessing user devices are checked for certificates, compliance, verified posture or real-time risk.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether devices report access-time attributes, those attributes are verified, and live device risk affects allow or deny. The NAC checklist reports NAC's Device Posture-Based Access entry says no client devices are deployed within the NAC environment. It does not yet establish the specific stage behavior. That does not answer whether devices accessing NAC must report or prove device characteristics, or whether real-time device risk affects resource access. Prior Optimal was unsupported. Next, iCAM/Entra: inspect NAC Conditional Access policy targeting, device filters/compliance grants, risk rules, and sign-in results.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** The STARS Device Posture-Based Access row is marked implemented/inherited by ICAM, but does not identify the device attribute checked.
- **Decision:** No defendable level established yet. PIV, RBAC, network firewalls, and hosting location are not themselves device-posture checks. Advanced needs verified device or virtual-asset insights.
- **Need:** ICAM/DISC: identify exact certificate, compliance, managed-device, or posture rule and its enforcement.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS lists device-posture-based access as inherited from ICAM without identifying the access-time device characteristic, verification mechanism or risk-based enforcement.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether devices report access-time attributes, those attributes are verified, and live device risk affects allow or deny. The checklist describes the STARS Device Posture-Based Access row is marked implemented/inherited by ICAM, but does not identify the device attribute checked. It does not yet establish the specific stage behavior. PIV, RBAC, network firewalls, and hosting location are not themselves device-posture checks. Advanced needs verified device or virtual-asset insights. Next, iCAM/DISC: identify exact certificate, compliance, managed-device, or posture rule and its enforcement.

</details>

### Device Threat Protection

**What CISA is asking:** what endpoint/virtual-asset protection is deployed automatically, centrally enforced, monitored and used for automated response.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC's Endpoint Security/AV entry says it uses no traditional endpoints and Defender is enabled for applicable resources.
- **Decision:** This confirms the architectural applicability issue and some protection, not an integrated centralized virtual-asset protection system with automated policy and compliance monitoring. Optimal is not supported.
- **Need:** In Defender, confirm plans/coverage for each resource type, alerts, workflow automation, and required runtime protection.
- **Source (direct checklist excerpt):** *Endpoint Security/AV* : “No endpoints that would require antivirus software exist on NAC. Defender is enabled for all devices and resource types.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC reports no traditional endpoint fleet and states Defender is enabled for applicable resource types. Integrated enforcement, monitoring and risk-driven response coverage for virtual assets require confirmation.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures what endpoint/virtual-asset protection is deployed automatically, centrally enforced, monitored and used for automated response. The NAC checklist reports NAC's Endpoint Security/AV entry says it uses no traditional endpoints and Defender is enabled for applicable resources. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. This confirms the architectural applicability issue and some protection, not an integrated centralized virtual-asset protection system with automated policy and compliance monitoring. Optimal is not supported. Next, in Defender, confirm plans/coverage for each resource type, alerts, workflow automation, and required runtime protection.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes centrally managed antivirus with automatically updated signatures and identifies Microsoft Defender AntiMalware, Tanium, and Tenable.
- **Decision:** Automated deployment/update elements support Initial. Unified consolidated protection, enforcement across most assets and automated containment for Advanced/Optimal remain unverified.
- **Need:** DISC: establish Windows/Linux asset coverage, agent status, central console integrations, response automation, and exclusions.
- **Source (direct checklist excerpt):** *VM/Server Hardening* : “STARS Legacy employs Microsoft Defender AntiMalware.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS identifies Microsoft Defender AntiMalware, Tanium and centrally managed daily antivirus updates. Unified enforcement across all hosts and automatic isolation/remediation are not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures what endpoint/virtual-asset protection is deployed automatically, centrally enforced, monitored and used for automated response. The STARS checklist reports STARS describes centrally managed antivirus with automatically updated signatures and identifies Microsoft Defender AntiMalware, Tanium, and Tenable. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Automated deployment/update elements support Initial. Unified consolidated protection, enforcement across most assets and automated containment for Advanced/Optimal remain unverified. Next, dISC: establish Windows/Linux asset coverage, agent status, central console integrations, response automation, and exclusions.

</details>

### Visibility and Analytics

**What CISA is asking:** whether automated asset inventory, endpoint monitoring and anomaly detection cover applicable devices and virtual assets.

#### NAC | **<u>INITIAL</u>**

- **Found:** The NAC subscription inventories PaaS resources; Defender and Azure monitoring report configurations and vulnerabilities.
- **Decision:** Automated resource visibility is documented, but the full device endpoint anomaly workflow and coverage of all virtual assets necessary for Advanced are not.
- **Need:** Check Azure Resource Graph/Defender inventory, discovered asset coverage, diagnostic streams and anomaly detections.
- **Source (direct checklist excerpt):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC has a documented Azure PaaS resource inventory and Defender security posture results. All-resource endpoint collection and automated anomaly detection are not described.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether automated asset inventory, endpoint monitoring and anomaly detection cover applicable devices and virtual assets. The checklist describes the NAC subscription inventories PaaS resources; Defender and Azure monitoring report configurations and vulnerabilities. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Automated resource visibility is documented, but the full device endpoint anomaly workflow and coverage of all virtual assets necessary for Advanced are not. Next, check Azure Resource Graph/Defender inventory, discovered asset coverage, diagnostic streams and anomaly detections.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS identifies hardware/software inventory, Tenable continuous vulnerability monitoring, Tanium, and system logs.
- **Decision:** Basic inventory and monitoring are established. Automated inventory and endpoint collection on all applicable Linux/Windows assets, as well as anomaly detection, are not demonstrated.
- **Need:** DISC: verify enrolled host list, scan frequency, endpoint detections, and ownership of provider-only telemetry.
- **Source (direct checklist excerpt):** *VM/Server Hardening* : “We have Tanium in place”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS documents host inventory and enterprise tools including Tanium, antivirus and vulnerability scanning. Comprehensive monitoring and anomaly analytics on all applicable hosts are unverified.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether automated asset inventory, endpoint monitoring and anomaly detection cover applicable devices and virtual assets. The STARS checklist reports STARS identifies hardware/software inventory, Tenable continuous vulnerability monitoring, Tanium, and system logs. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Basic inventory and monitoring are established. Automated inventory and endpoint collection on all applicable Linux/Windows assets, as well as anomaly detection, are not demonstrated. Next, dISC: verify enrolled host list, scan frequency, endpoint detections, and ownership of provider-only telemetry.

</details>

### Automation and Orchestration

**What CISA is asking:** whether tools automatically register, provision, configure, isolate, remediate and deprovision assets.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC uses PaaS; meeting notes mention infrastructure-as-code and platform-managed workflows.
- **Decision:** No defendable level established yet. The checklist does not document a specific automated device or virtual-asset registration, isolation, remediation, or deprovisioning flow. Managed hosting alone is insufficient.
- **Need:** Azure/platform owner: show provisioning pipeline, policy automation, alerts-to-remediation, and deletion workflow.
- **Source (direct checklist excerpt):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC is Azure PaaS-hosted, but the checklist does not identify an automated asset provisioning-to-removal workflow or device/virtual asset isolation process.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether tools automatically register, provision, configure, isolate, remediate and deprovision assets. The NAC checklist reports NAC uses PaaS; meeting notes mention infrastructure-as-code and platform-managed workflows. It does not yet establish the specific stage behavior. The checklist does not document a specific automated device or virtual-asset registration, isolation, remediation, or deprovisioning flow. Managed hosting alone is insufficient. Next, azure/platform owner: show provisioning pipeline, policy automation, alerts-to-remediation, and deletion workflow.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS documents automated AV-signature updates and enterprise-managed patching/scanning.
- **Decision:** No defendable level established yet. That does not show automatic provisioning/deprovisioning or automated identification and isolation of noncompliant devices.
- **Need:** DISC/CEC: demonstrate one noncompliant-host lifecycle, including discovery, isolation, remediation and return to service.
- **Source (direct checklist excerpt):** *PKI Management / VM/Server Hardening* : “For the most part, OS patches/etc. are handled via satellite server managed by CEC/DISC.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS uses centralized patching and automatic antivirus definition updates. This does not establish automated registration, isolation, remediation and deprovisioning of noncompliant assets.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether tools automatically register, provision, configure, isolate, remediate and deprovision assets. The STARS checklist reports STARS documents automated AV-signature updates and enterprise-managed patching/scanning. It does not yet establish the specific stage behavior. That does not show automatic provisioning/deprovisioning or automated identification and isolation of noncompliant devices. Next, dISC/CEC: demonstrate one noncompliant-host lifecycle, including discovery, isolation, remediation and return to service.

</details>

### Governance

**What CISA is asking:** whether policies govern assets across acquisition through retirement, and how automated their enforcement is.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC cites SSP/CM Plan, cloud security requirements, Azure Defender security posture, and configuration review.
- **Decision:** Policies and lifecycle expectations exist. Proof of enterprise-wide automation of asset governance and all applicable cloud resources is incomplete.
- **Need:** Review policy-assignment scope, approved exceptions, asset ownership, and enforcement audit trail.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC maintains resource inventory and documents configuration deviations through Azure security posture processes, supported by SSP/CM governance. Complete enterprise-wide automatic asset-policy enforcement is unverified.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether policies govern assets across acquisition through retirement, and how automated their enforcement is. The NAC checklist reports NAC cites SSP/CM Plan, cloud security requirements, Azure Defender security posture, and configuration review. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Policies and lifecycle expectations exist. Proof of enterprise-wide automation of asset governance and all applicable cloud resources is incomplete. Next, review policy-assignment scope, approved exceptions, asset ownership, and enforcement audit trail.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS has SSP/CMP, asset listings, baseline requirements, GFE controls, change control and enterprise hosting responsibilities.
- **Decision:** Formal lifecycle governance exists, but automated policy enforcement over all network-connected devices and virtual assets is not established.
- **Need:** DISC/CEC: supply baseline compliance reports, enterprise control scope and policy enforcement mechanisms.
- **Source (direct checklist excerpt):** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS references SSP/CMP, secure host baselines, centrally managed patching and configuration responsibilities. Fully automated governance of all hosted assets is unverified.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether policies govern assets across acquisition through retirement, and how automated their enforcement is. The STARS checklist reports STARS has SSP/CMP, asset listings, baseline requirements, GFE controls, change control and enterprise hosting responsibilities. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Formal lifecycle governance exists, but automated policy enforcement over all network-connected devices and virtual assets is not established. Next, dISC/CEC: supply baseline compliance reports, enterprise control scope and policy enforcement mechanisms.

</details>

## Networks

### Network Segmentation

**What CISA is asking:** which workloads have isolated service-specific ingress and egress versus broad perimeter segments, and whether connections are JIT.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC describes VNets and private connectivity between APIM and storage, with WAF/App Gateway for applicable entry points. The checklist's Network Segmentation row is marked Planned.
- **Decision:** Some critical workload isolation is documented, but broad micro-perimeter coverage and dynamic just-in-time interconnections are not. Planned status must not be silently treated as completion.
- **Need:** Azure: validate current subnet, NSG, route, private endpoint, APIM and WAF associations and exact production scope.
- **Source (direct checklist excerpt):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC describes VNets and private connectivity between APIM and storage, with WAF/App Gateway for applicable entry points. The checklist's Network Segmentation row is marked Planned. Some critical workload isolation is documented, but broad micro-perimeter coverage and dynamic just-in-time interconnections are not. Planned status must not be silently treated as completion.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures which workloads have isolated service-specific ingress and egress versus broad perimeter segments, and whether connections are JIT. The NAC checklist reports NAC describes VNets and private connectivity between APIM and storage, with WAF/App Gateway for applicable entry points. The checklist's Network Segmentation row is marked Planned. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Some critical workload isolation is documented, but broad micro-perimeter coverage and dynamic just-in-time interconnections are not. Planned status must not be silently treated as completion. Next, azure: validate current subnet, NSG, route, private endpoint, APIM and WAF associations and exact production scope.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes a three-tier architecture, DMZ for OSA/ORA, enterprise firewalls and separated internal boundaries.
- **Decision:** Critical workload isolation exists. Per-application ingress/egress micro-perimeters across most workloads are not established.
- **Need:** DISC network owner: review current rule sets, segment mappings and any micro-segmentation.
- **Source (direct checklist excerpt):** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS describes a three-tier architecture, DMZ for OSA/ORA, enterprise firewalls and separated internal boundaries. Critical workload isolation exists. Per-application ingress/egress micro-perimeters across most workloads are not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures which workloads have isolated service-specific ingress and egress versus broad perimeter segments, and whether connections are JIT. The STARS checklist reports STARS describes a three-tier architecture, DMZ for OSA/ORA, enterprise firewalls and separated internal boundaries. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Critical workload isolation exists. Per-application ingress/egress micro-perimeters across most workloads are not established. Next, dISC network owner: review current rule sets, segment mappings and any micro-segmentation.

</details>

### Network Traffic Management

**What CISA is asking:** whether application traffic profiles and rules are reviewed manually, adjusted dynamically, and prioritized by risk.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC identifies Azure routing, NSGs and APIM/App Gateway traffic controls.
- **Decision:** No defendable level established yet. These are traffic-control mechanisms, not proof of application profiles, manual profile assessments, or dynamic risk-responsive optimization.
- **Need:** Azure/network owner: show application traffic profiles, reviews and rule-change automation.
- **Source (direct checklist excerpt):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC identifies Azure routing, NSGs and APIM/App Gateway traffic controls. These are traffic-control mechanisms, not proof of application profiles, manual profile assessments, or dynamic risk-responsive optimization.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether application traffic profiles and rules are reviewed manually, adjusted dynamically, and prioritized by risk. The NAC checklist reports NAC identifies Azure routing, NSGs and APIM/App Gateway traffic controls. It does not yet establish the specific stage behavior. These are traffic-control mechanisms, not proof of application profiles, manual profile assessments, or dynamic risk-responsive optimization. Next, azure/network owner: show application traffic profiles, reviews and rule-change automation.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS documents static firewalls, ports/protocols, IDS/IPS, URL filtering, and DMZ traffic controls.
- **Decision:** No defendable level established yet. The checklist does not establish application traffic profiles or their periodic assessment, let alone dynamic risk-aware optimization.
- **Need:** DISC network owner: supply network flow profiles, review cadence and change mechanism.
- **Source (direct checklist excerpt):** *Network Segmentation* : “AJP over 8009”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS documents static firewalls, ports/protocols, IDS/IPS, URL filtering, and DMZ traffic controls. The checklist does not establish application traffic profiles or their periodic assessment, let alone dynamic risk-aware optimization.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether application traffic profiles and rules are reviewed manually, adjusted dynamically, and prioritized by risk. The STARS checklist reports STARS documents static firewalls, ports/protocols, IDS/IPS, URL filtering, and DMZ traffic controls. It does not yet establish the specific stage behavior. The checklist does not establish application traffic profiles or their periodic assessment, let alone dynamic risk-aware optimization. Next, dISC network owner: supply network flow profiles, review cadence and change mechanism.

</details>

### Traffic Encryption

**What CISA is asking:** how much internal and external traffic is encrypted and whether keys/certificates rotate and algorithms adapt.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC's Encryption in Transit row is Fully Implemented and says function/web apps are configured for HTTPS and TLS 1.2.
- **Decision:** Protected application traffic supports Initial. Universal internal/external protocol coverage, automated certificate/key rotation and cryptographic agility needed for Advanced are not established.
- **Need:** Azure: inspect minimum TLS, HTTPS-only settings, internal service-to-service links and certificate rotation.
- **Source (direct checklist excerpt):** *Encryption in Transit* : “all function apps and web applications are configured for both HTTPS using TLS 1.2”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC's Encryption in Transit row is Fully Implemented and says function/web apps are configured for HTTPS and TLS 1.2. Protected application traffic supports Initial. Universal internal/external protocol coverage, automated certificate/key rotation and cryptographic agility needed for Advanced are not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures how much internal and external traffic is encrypted and whether keys/certificates rotate and algorithms adapt. The NAC checklist reports NAC's Encryption in Transit row is Fully Implemented and says function/web apps are configured for HTTPS and TLS 1.2. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Protected application traffic supports Initial. Universal internal/external protocol coverage, automated certificate/key rotation and cryptographic agility needed for Advanced are not established. Next, azure: inspect minimum TLS, HTTPS-only settings, internal service-to-service links and certificate rotation.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS documents HTTPS/TLS, SQL connection encryption, IPsec and PKI; its Encryption in Transit row is Partially Implemented and notes AJP/8009.
- **Decision:** Some protected traffic supports Initial, but there is an explicit partial-implementation flag and unverified internal paths.
- **Need:** DISC/application owner: enumerate every connection, including AJP, and provide transport-encryption configuration.
- **Source (direct checklist excerpt):** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS documents HTTPS/TLS, SQL connection encryption, IPsec and PKI; its Encryption in Transit row is Partially Implemented and notes AJP/8009. Some protected traffic supports Initial, but there is an explicit partial-implementation flag and unverified internal paths.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures how much internal and external traffic is encrypted and whether keys/certificates rotate and algorithms adapt. The STARS checklist reports STARS documents HTTPS/TLS, SQL connection encryption, IPsec and PKI; its Encryption in Transit row is Partially Implemented and notes AJP/8009. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Some protected traffic supports Initial, but there is an explicit partial-implementation flag and unverified internal paths. Next, dISC/application owner: enumerate every connection, including AJP, and provide transport-encryption configuration.

</details>

### Network Resilience

**What CISA is asking:** whether network services are redundant, dynamically available and adapted to mission needs.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC is hosted on Azure PaaS, which offers resilience options.
- **Decision:** No defendable level established yet. No evidence in the checklist confirms NAC's chosen redundancy, zone/region configuration, failover testing or dynamic availability management. Provider capability cannot replace deployment evidence.
- **Need:** Azure: check service SKU/zone configuration, failover, outage tests and RTO/RPO.
- **Source (direct checklist excerpt):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC is hosted on Azure PaaS, which offers resilience options. No evidence in the checklist confirms NAC's chosen redundancy, zone/region configuration, failover testing or dynamic availability management. Provider capability cannot replace deployment evidence.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether network services are redundant, dynamically available and adapted to mission needs. The NAC checklist reports NAC is hosted on Azure PaaS, which offers resilience options. It does not yet establish the specific stage behavior. No evidence in the checklist confirms NAC's chosen redundancy, zone/region configuration, failover testing or dynamic availability management. Provider capability cannot replace deployment evidence. Next, azure: check service SKU/zone configuration, failover, outage tests and RTO/RPO.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes clustered web/application servers, a DISC DR site and contingency/backups.
- **Decision:** The architecture provides resilience beyond an isolated workload, but dynamic majority-of-applications network resilience is not documented.
- **Need:** DISC/DR owner: show failover design/test outcomes, service scope and recovery objectives.
- **Source (direct checklist excerpt):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS describes clustered web/application servers, a DISC DR site and contingency/backups. The architecture provides resilience beyond an isolated workload, but dynamic majority-of-applications network resilience is not documented.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether network services are redundant, dynamically available and adapted to mission needs. The STARS checklist reports STARS describes clustered web/application servers, a DISC DR site and contingency/backups. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. The architecture provides resilience beyond an isolated workload, but dynamic majority-of-applications network resilience is not documented. Next, dISC/DR owner: show failover design/test outcomes, service scope and recovery objectives.

</details>

### Visibility and Analytics

**What CISA is asking:** whether network telemetry creates detections, correlations, and cross-environment awareness.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC forwards cloud/application logs to Splunk and has Defender monitoring and firewall telemetry where enabled.
- **Decision:** No defendable level established yet. The CISA network capability asks about network anomaly detection and correlation across environments; simply forwarding logs does not prove that.
- **Need:** Azure/SOC: enumerate network/flow/WAF/IDS telemetry, analytic rules, triage and hunting coverage.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring* : “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC forwards cloud/application logs to Splunk and has Defender monitoring and firewall telemetry where enabled. The CISA network capability asks about network anomaly detection and correlation across environments; simply forwarding logs does not prove that.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether network telemetry creates detections, correlations, and cross-environment awareness. The NAC checklist reports NAC forwards cloud/application logs to Splunk and has Defender monitoring and firewall telemetry where enabled. It does not yet establish the specific stage behavior. The CISA network capability asks about network anomaly detection and correlation across environments; simply forwarding logs does not prove that. Next, azure/SOC: enumerate network/flow/WAF/IDS telemetry, analytic rules, triage and hunting coverage.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes enterprise firewall/IDS monitoring, security-event forwarding and recurring review.
- **Decision:** Known-indicator-based monitoring is documented at the enterprise layer. Automated threat correlation across multiple network sources and environments is not established.
- **Need:** DISC/SOC: identify forwarded IDS/firewall sources, alerts, and correlation detections.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS describes enterprise firewall/IDS monitoring, security-event forwarding and recurring review. Known-indicator-based monitoring is documented at the enterprise layer. Automated threat correlation across multiple network sources and environments is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether network telemetry creates detections, correlations, and cross-environment awareness. The STARS checklist reports STARS describes enterprise firewall/IDS monitoring, security-event forwarding and recurring review. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Known-indicator-based monitoring is documented at the enterprise layer. Automated threat correlation across multiple network sources and environments is not established. Next, dISC/SOC: identify forwarded IDS/firewall sources, alerts, and correlation detections.

</details>

### Automation and Orchestration

**What CISA is asking:** whether network resources, policies and configuration are managed by automated change tools or IaC.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** The meeting mentions NAC IaC, but the NAC checklist does not document a specific automated network configuration lifecycle.
- **Decision:** No defendable level established yet. Presence of PaaS or cloud routing does not prove CI/CD-managed networking, automated change expiration, or risk-driven reconfiguration.
- **Need:** Azure/DevOps: inspect infrastructure repositories, deployment runs, approvals and automated rule expiry.
- **Source (direct checklist excerpt):** *Network Architecture* : “Architecture Diagrams - Network, Cloud, Security, etc.” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> The meeting mentions NAC IaC, but the NAC checklist does not document a specific automated network configuration lifecycle. Presence of PaaS or cloud routing does not prove CI/CD-managed networking, automated change expiration, or risk-driven reconfiguration.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether network resources, policies and configuration are managed by automated change tools or IaC. The checklist describes the meeting mentions NAC IaC, but the NAC checklist does not document a specific automated network configuration lifecycle. It does not yet establish the specific stage behavior. Presence of PaaS or cloud routing does not prove CI/CD-managed networking, automated change expiration, or risk-driven reconfiguration. Next, azure/DevOps: inspect infrastructure repositories, deployment runs, approvals and automated rule expiry.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS network services are operated through DISC/CEC enterprise infrastructure.
- **Decision:** No defendable level established yet. Inherited management is not proof of automated configuration/change lifecycle. No specific network IaC or rule-expiration mechanism is documented.
- **Need:** DISC network engineering: provide automation tooling and sample policy change records.
- **Source (direct checklist excerpt):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS network services are operated through DISC/CEC enterprise infrastructure. Inherited management is not proof of automated configuration/change lifecycle. No specific network IaC or rule-expiration mechanism is documented.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether network resources, policies and configuration are managed by automated change tools or IaC. The STARS checklist reports STARS network services are operated through DISC/CEC enterprise infrastructure. It does not yet establish the specific stage behavior. Inherited management is not proof of automated configuration/change lifecycle. No specific network IaC or rule-expiration mechanism is documented. Next, dISC network engineering: provide automation tooling and sample policy change records.

</details>

### Governance

**What CISA is asking:** whether common enterprise network policy is tailored, automated, periodically updated and context-sensitive.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC has documented network architecture and cloud-security expectations with application-specific firewall and private-link configuration.
- **Decision:** Tailored network protections are identifiable, but fully automated enterprise policy implementation and dynamic lifecycle updates are not proven.
- **Need:** Network/Azure governance owner: confirm policy scope, exception tracking and rule recertification.
- **Source (direct checklist excerpt):** *Firewall/IDS/IPS / Web Application Firewall* : “WAF is in place and configured EXCEPT for APIM.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC has documented network architecture and cloud-security expectations with application-specific firewall and private-link configuration. Tailored network protections are identifiable, but fully automated enterprise policy implementation and dynamic lifecycle updates are not proven.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether common enterprise network policy is tailored, automated, periodically updated and context-sensitive. The NAC checklist indicates NAC has documented network architecture and cloud-security expectations with application-specific firewall and private-link configuration. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Tailored network protections are identifiable, but fully automated enterprise policy implementation and dynamic lifecycle updates are not proven. Next, network/Azure governance owner: confirm policy scope, exception tracking and rule recertification.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS combines USDA/DISC network governance with system-specific DMZ, firewall and change-control requirements.
- **Decision:** Enterprise rules are tailored to segments. Automation enabling transition from perimeter-focused protection is not demonstrated.
- **Need:** DISC: show governance policy mapping and automation for network security changes.
- **Source (direct checklist excerpt):** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS combines USDA/DISC network governance with system-specific DMZ, firewall and change-control requirements. Enterprise rules are tailored to segments. Automation enabling transition from perimeter-focused protection is not demonstrated.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether common enterprise network policy is tailored, automated, periodically updated and context-sensitive. The STARS checklist reports STARS combines USDA/DISC network governance with system-specific DMZ, firewall and change-control requirements. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Enterprise rules are tailored to segments. Automation enabling transition from perimeter-focused protection is not demonstrated. Next, dISC: show governance policy mapping and automation for network security changes.

</details>

## Applications and Workloads

### Application Access

**What CISA is asking:** whether app authorization uses identity, device, resource and time context rather than only static RBAC.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC authenticates via Azure/enterprise SSO and uses authorization controls described as least privilege.
- **Decision:** No defendable level established yet. No evidence shows contextual authorization per request using identity/device/time and expiry, or continuous behavioral authorization.
- **Need:** App/ICAM: inspect authorization rules, access tokens/expiry, step-up conditions and entitlement review.
- **Source (direct checklist excerpt):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC authenticates via Azure/enterprise SSO and uses authorization controls described as least privilege. No evidence shows contextual authorization per request using identity/device/time and expiry, or continuous behavioral authorization.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether app authorization uses identity, device, resource and time context rather than only static RBAC. The NAC checklist reports NAC authenticates via Azure/enterprise SSO and uses authorization controls described as least privilege. It does not yet establish the specific stage behavior. No evidence shows contextual authorization per request using identity/device/time and expiry, or continuous behavioral authorization. Next, app/ICAM: inspect authorization rules, access tokens/expiry, step-up conditions and entitlement review.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS uses eAuthentication/EAD with application RBAC and privileges stored in FNS Common DB.
- **Decision:** No defendable level established yet. RBAC is documented; contextual access attributes, time-bounded access decisions, and ongoing risk-based authorization are not.
- **Need:** App/ICAM: show effective access decisions, time/context factors and privileged-role reviews.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS uses eAuthentication/EAD with application RBAC and privileges stored in FNS Common DB. RBAC is documented; contextual access attributes, time-bounded access decisions, and ongoing risk-based authorization are not.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether app authorization uses identity, device, resource and time context rather than only static RBAC. The STARS checklist reports STARS uses eAuthentication/EAD with application RBAC and privileges stored in FNS Common DB. It does not yet establish the specific stage behavior. RBAC is documented; contextual access attributes, time-bounded access decisions, and ongoing risk-based authorization are not. Next, app/ICAM: show effective access decisions, time/context factors and privileged-role reviews.

</details>

### Application Threat Protections

**What CISA is asking:** whether protections guard specific application workflows and threats, not simply generic perimeter traffic.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC has WAF/App Gateway/Front Door controls for applicable apps plus Defender, Invicti and SonarQube. The checklist notes APIM coverage exceptions or pending mitigations.
- **Decision:** Layered and some application-specific protections exist, but protection integrated into all application workflows is not established. SAST/DAST are tests, not proof of runtime enforcement.
- **Need:** Azure/AppSec: confirm per-endpoint WAF coverage, enforced rules, TLS-inspection boundaries and protection for APIM.
- **Source (direct checklist excerpt):** *Firewall/IDS/IPS / Web Application Firewall* : “WAF is in place and configured EXCEPT for APIM.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC has WAF/App Gateway/Front Door controls for applicable apps plus Defender, Invicti and SonarQube. The checklist notes APIM coverage exceptions or pending mitigations. Layered and some application-specific protections exist, but protection integrated into all application workflows is not established. SAST/DAST are tests, not proof of runtime enforcement.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether protections guard specific application workflows and threats, not simply generic perimeter traffic. The NAC checklist reports NAC has WAF/App Gateway/Front Door controls for applicable apps plus Defender, Invicti and SonarQube. The checklist notes APIM coverage exceptions or pending mitigations. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Layered and some application-specific protections exist, but protection integrated into all application workflows is not established. SAST/DAST are tests, not proof of runtime enforcement. Next, azure/AppSec: confirm per-endpoint WAF coverage, enforced rules, TLS-inspection boundaries and protection for APIM.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS lists IDS/IPS, enterprise firewalls, SonarQube, Invicti, Tenable and a WAF requirement with unclear actual coverage.
- **Decision:** Some protections are present. Tool listing does not establish advanced protections tailored to all application workflows.
- **Need:** DISC/AppSec: distinguish WAF from network firewall, validate OSA/ORA coverage and runtime protections.
- **Source (direct checklist excerpt):** *Host Audit Logging / Web Application Scanning* : “STARS is being scanned through Invicti.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS lists IDS/IPS, enterprise firewalls, SonarQube, Invicti, Tenable and a WAF requirement with unclear actual coverage. Some protections are present. Tool listing does not establish advanced protections tailored to all application workflows.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether protections guard specific application workflows and threats, not simply generic perimeter traffic. The STARS checklist reports STARS lists IDS/IPS, enterprise firewalls, SonarQube, Invicti, Tenable and a WAF requirement with unclear actual coverage. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Some protections are present. Tool listing does not establish advanced protections tailored to all application workflows. Next, dISC/AppSec: distinguish WAF from network firewall, validate OSA/ORA coverage and runtime protections.

</details>

### Accessible Applications

**What CISA is asking:** how many applicable mission-critical applications authorized users can access securely without broad network exposure.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC documentation describes protected Azure endpoints, VNet/private links and application gateway/APIM paths.
- **Decision:** No defendable level established yet. The CISA criterion asks how many applicable mission-critical applications are directly available to authorized users on public/private networks. An endpoint diagram does not show that coverage or authorized-user access pattern.
- **Need:** Application owner: map each critical NAC application and its authorized access path.
- **Source (direct checklist excerpt):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC documentation describes protected Azure endpoints, VNet/private links and application gateway/APIM paths. The CISA criterion asks how many applicable mission-critical applications are directly available to authorized users on public/private networks. An endpoint diagram does not show that coverage or authorized-user access pattern.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures how many applicable mission-critical applications authorized users can access securely without broad network exposure. The NAC checklist reports NAC documentation describes protected Azure endpoints, VNet/private links and application gateway/APIM paths. It does not yet establish the specific stage behavior. The CISA criterion asks how many applicable mission-critical applications are directly available to authorized users on public/private networks. An endpoint diagram does not show that coverage or authorized-user access pattern. Next, application owner: map each critical NAC application and its authorized access path.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS describes external OSA/ORA components available through DMZ-protected paths and internal restricted applications.
- **Decision:** Some applicable critical services are made available through protected network connections. The record does not show that most/all applicable apps meet Advanced/Optimal.
- **Need:** App/DISC: identify all mission-critical STARS apps and whether authorized users can reach each via public/private paths.
- **Source (direct checklist excerpt):** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS describes external OSA/ORA components available through DMZ-protected paths and internal restricted applications. Some applicable critical services are made available through protected network connections. The record does not show that most/all applicable apps meet Advanced/Optimal.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures how many applicable mission-critical applications authorized users can access securely without broad network exposure. The STARS checklist reports STARS describes external OSA/ORA components available through DMZ-protected paths and internal restricted applications. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Some applicable critical services are made available through protected network connections. The record does not show that most/all applicable apps meet Advanced/Optimal. Next, app/DISC: identify all mission-critical STARS apps and whether authorized users can reach each via public/private paths.

</details>

### Secure Application Development and Deployment Workflow

**What CISA is asking:** how development, testing, deployment, approvals and production access are automated and separated.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC says security testing is CI/CD-integrated and describes separate development, test and preproduction environments.
- **Decision:** Automation and environment separation support Initial. There is no proof of coordinated dev/security/ops responsibilities, removal of developer access to production, or immutable deployment.
- **Need:** DevOps: provide pipeline definition, environment gates, approval records and production access restrictions.
- **Source (direct checklist excerpt):** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC says security testing is CI/CD-integrated and describes separate development, test and preproduction environments. Automation and environment separation support Initial. There is no proof of coordinated dev/security/ops responsibilities, removal of developer access to production, or immutable deployment.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures how development, testing, deployment, approvals and production access are automated and separated. The NAC checklist reports NAC says security testing is CI/CD-integrated and describes separate development, test and preproduction environments. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Automation and environment separation support Initial. There is no proof of coordinated dev/security/ops responsibilities, removal of developer access to production, or immutable deployment. Next, devOps: provide pipeline definition, environment gates, approval records and production access restrictions.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS describes Agile SDLC, Jira, Remedy, TFS, QA, UAT and staging, plus formal change control.
- **Decision:** No defendable level established yet. The checklist does not establish automated code deployment or CI/CD policy enforcement across legacy and current components, so Initial is not confirmed.
- **Need:** STARS development team: supply current pipeline and release records for Legacy versus 3.0.
- **Source (direct checklist excerpt):** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS describes Agile SDLC, Jira, Remedy, TFS, QA, UAT and staging, plus formal change control. The checklist does not establish automated code deployment or CI/CD policy enforcement across legacy and current components, so Initial is not confirmed.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures how development, testing, deployment, approvals and production access are automated and separated. The STARS checklist reports STARS describes Agile SDLC, Jira, Remedy, TFS, QA, UAT and staging, plus formal change control. It does not yet establish the specific stage behavior. The checklist does not establish automated code deployment or CI/CD policy enforcement across legacy and current components, so Initial is not confirmed. Next, sTARS development team: supply current pipeline and release records for Legacy versus 3.0.

</details>

### Application Security Testing

**What CISA is asking:** whether SAST/DAST and other security tests occur during the development lifecycle, gate releases and cover deployed workloads.

#### NAC | **<u>ADVANCED</u>**

- **Found:** NAC explicitly states that SonarQube scans code every commit, Invicti runs scheduled DAST, and SAST/DAST are integrated with CI/CD.
- **Decision:** This directly supports integration into development/deployment and periodic dynamic testing. Optimal adds enterprise-wide coverage throughout the lifecycle, which the NAC-only evidence cannot establish.
- **Need:** AppSec/DevOps: verify scan executions, target environments and release gates; do not equate checklist Fully Implemented with enterprise-wide Optimal.
- **Source (direct checklist excerpt):** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Excel-ready notes**

> <strong><u>ADVANCED</u></strong>
>
> NAC explicitly states that SonarQube scans code every commit, Invicti runs scheduled DAST, and SAST/DAST are integrated with CI/CD. This directly supports integration into development/deployment and periodic dynamic testing. Optimal adds enterprise-wide coverage throughout the lifecycle, which the NAC-only evidence cannot establish.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether SAST/DAST and other security tests occur during the development lifecycle, gate releases and cover deployed workloads. The NAC checklist reports NAC explicitly states that SonarQube scans code every commit, Invicti runs scheduled DAST, and SAST/DAST are integrated with CI/CD. The documented scope is the basis for an Advanced working placement; a higher level is not established by the current record. This directly supports integration into development/deployment and periodic dynamic testing. Optimal adds enterprise-wide coverage throughout the lifecycle, which the NAC-only evidence cannot establish. Next, appSec/DevOps: verify scan executions, target environments and release gates; do not equate checklist Fully Implemented with enterprise-wide Optimal.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS notes indicate SonarQube, Invicti and Tenable use, but older narrative says Legacy STARS lacked defined pre-release SAST procedures and CI/CD integration.
- **Decision:** No defendable level established yet. Current scanning is reported; timing relative to deployments and integration across components are contradictory or undocumented.
- **Need:** AppSec: reconcile legacy/current practices, scan schedules, and whether builds/releases are gated.
- **Source (direct checklist excerpt):** *Static Application Security Testing / Database Audit Logging* : “STARS is being scanned through SonarQube.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS notes indicate SonarQube, Invicti and Tenable use, but older narrative says Legacy STARS lacked defined pre-release SAST procedures and CI/CD integration. Current scanning is reported; timing relative to deployments and integration across components are contradictory or undocumented.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether SAST/DAST and other security tests occur during the development lifecycle, gate releases and cover deployed workloads. The STARS checklist reports STARS notes indicate SonarQube, Invicti and Tenable use, but older narrative says Legacy STARS lacked defined pre-release SAST procedures and CI/CD integration. It does not yet establish the specific stage behavior. Current scanning is reported; timing relative to deployments and integration across components are contradictory or undocumented. Next, appSec: reconcile legacy/current practices, scan schedules, and whether builds/releases are gated.

</details>

### Visibility and Analytics

**What CISA is asking:** whether app telemetry and workload profiles are analyzed automatically with enterprise-wide coverage.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC reports application and platform logs forwarded to Splunk and Azure analytics enabled.
- **Decision:** No defendable level established yet. This establishes telemetry, not automated profiling, full application/dependency visibility or dynamic enterprise-wide monitoring per CISA.
- **Need:** SOC/App team: provide application profiling, coverage inventory, alerting and log completeness.
- **Source (direct checklist excerpt):** *Application Audit Logging / Database Audit Logging* : “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC reports application and platform logs forwarded to Splunk and Azure analytics enabled. This establishes telemetry, not automated profiling, full application/dependency visibility or dynamic enterprise-wide monitoring per CISA.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether app telemetry and workload profiles are analyzed automatically with enterprise-wide coverage. The NAC checklist reports NAC reports application and platform logs forwarded to Splunk and Azure analytics enabled. It does not yet establish the specific stage behavior. This establishes telemetry, not automated profiling, full application/dependency visibility or dynamic enterprise-wide monitoring per CISA. Next, sOC/App team: provide application profiling, coverage inventory, alerting and log completeness.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS describes Tomcat logging, Splunk and recurring audit reviews.
- **Decision:** No defendable level established yet. Automated application profiling or comprehensive analytics of most workloads is not established.
- **Need:** SOC/App team: show application service health, inventory, log analytics and automation coverage.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS describes Tomcat logging, Splunk and recurring audit reviews. Automated application profiling or comprehensive analytics of most workloads is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether app telemetry and workload profiles are analyzed automatically with enterprise-wide coverage. The STARS checklist reports STARS describes Tomcat logging, Splunk and recurring audit reviews. It does not yet establish the specific stage behavior. Automated application profiling or comprehensive analytics of most workloads is not established. Next, sOC/App team: show application service health, inventory, log analytics and automation coverage.

</details>

### Automation and Orchestration

**What CISA is asking:** whether workload configuration responds automatically to environmental and security changes.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC has CI/CD-integrated security testing and some Azure-managed deployment capability.
- **Decision:** No defendable level established yet. Automated testing does not prove automated application configuration changes to respond to security or environmental changes.
- **Need:** DevOps/platform: identify configuration-management automation and incident-triggered application changes.
- **Source (direct checklist excerpt):** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC has CI/CD-integrated security testing and some Azure-managed deployment capability. Automated testing does not prove automated application configuration changes to respond to security or environmental changes.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether workload configuration responds automatically to environmental and security changes. The NAC checklist reports NAC has CI/CD-integrated security testing and some Azure-managed deployment capability. It does not yet establish the specific stage behavior. Automated testing does not prove automated application configuration changes to respond to security or environmental changes. Next, devOps/platform: identify configuration-management automation and incident-triggered application changes.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS has enterprise scanning and DISC hosting, but the checklist documents no automated application configuration response.
- **Decision:** No defendable level established yet. Periodic scanning and provider operations should not be substituted for this application-specific CISA orchestration function.
- **Need:** STARS app/DISC: show workflow/runbooks and evidence of automatic workload configuration adjustments.
- **Source (direct checklist excerpt):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS has enterprise scanning and DISC hosting, but the checklist documents no automated application configuration response. Periodic scanning and provider operations should not be substituted for this application-specific CISA orchestration function.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether workload configuration responds automatically to environmental and security changes. The STARS checklist reports STARS has enterprise scanning and DISC hosting, but the checklist documents no automated application configuration response. It does not yet establish the specific stage behavior. Periodic scanning and provider operations should not be substituted for this application-specific CISA orchestration function. Next, sTARS app/DISC: show workflow/runbooks and evidence of automatic workload configuration adjustments.

</details>

### Governance

**What CISA is asking:** whether tailored application policy is automatically enforced during development, deployment and change.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC has documented development security requirements, change requests and CI/CD scanning.
- **Decision:** No defendable level established yet. The criterion focuses on policy enforcement during development/deployment; whether policies are automated as pipeline gates is not demonstrated.
- **Need:** DevSecOps/governance: verify policy gates, mandatory approvals, violations and override records.
- **Source (direct checklist excerpt):** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC has documented development security requirements, change requests and CI/CD scanning. The criterion focuses on policy enforcement during development/deployment; whether policies are automated as pipeline gates is not demonstrated.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether tailored application policy is automatically enforced during development, deployment and change. The NAC checklist reports NAC has documented development security requirements, change requests and CI/CD scanning. It does not yet establish the specific stage behavior. The criterion focuses on policy enforcement during development/deployment; whether policies are automated as pipeline gates is not demonstrated. Next, devSecOps/governance: verify policy gates, mandatory approvals, violations and override records.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS has SSP, Agile SDLC, CMP, CCB and security SOPs.
- **Decision:** No defendable level established yet. Strong documentation does not itself prove automated policy enforcement throughout the application deployment lifecycle.
- **Need:** STARS development/governance: supply gate, release, exception, and policy enforcement evidence.
- **Source (direct checklist excerpt):** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS has SSP, Agile SDLC, CMP, CCB and security SOPs. Strong documentation does not itself prove automated policy enforcement throughout the application deployment lifecycle.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether tailored application policy is automatically enforced during development, deployment and change. The STARS checklist reports STARS has SSP, Agile SDLC, CMP, CCB and security SOPs. It does not yet establish the specific stage behavior. Strong documentation does not itself prove automated policy enforcement throughout the application deployment lifecycle. Next, sTARS development/governance: supply gate, release, exception, and policy enforcement evidence.

</details>

## Data

### Data Inventory Management

**What CISA is asking:** whether actual enterprise data objects, not just hosting resources, are discovered and tracked automatically.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC's Azure subscription, SSP and CM Plan inventory cloud resources and databases/storage accounts.
- **Decision:** No defendable level established yet. A cloud resource inventory is not evidence of inventory of data objects on-premises/cloud, automated discovery, or loss-prevention categorization.
- **Need:** Data/Azure owner: show Purview/equivalent scans, catalogs, object inventories and coverage.
- **Source (direct checklist excerpt):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC's Azure subscription, SSP and CM Plan inventory cloud resources and databases/storage accounts. A cloud resource inventory is not evidence of inventory of data objects on-premises/cloud, automated discovery, or loss-prevention categorization.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether actual enterprise data objects, not just hosting resources, are discovered and tracked automatically. The NAC checklist reports NAC's Azure subscription, SSP and CM Plan inventory cloud resources and databases/storage accounts. It does not yet establish the specific stage behavior. A cloud resource inventory is not evidence of inventory of data objects on-premises/cloud, automated discovery, or loss-prevention categorization. Next, data/Azure owner: show Purview/equivalent scans, catalogs, object inventories and coverage.

</details>

#### STARS | **<u>TRADITIONAL</u>**

- **Found:** STARS SSP, PIA, DFDs and database documentation identify SQL data stores and sensitive information types.
- **Decision:** Documented manual identification of some data is supported. Automated enterprise-wide data discovery/inventory is not established.
- **Need:** STARS data owner: check actual data catalog and automated discovery coverage.
- **Source (direct checklist excerpt):** *Network Segmentation / Privacy Impact Assessment* : “Data is stored in Microsoft SQL server (PII encrypted).”

**Excel-ready notes**

> <strong><u>TRADITIONAL</u></strong>
>
> STARS SSP, PIA, DFDs and database documentation identify SQL data stores and sensitive information types. Documented manual identification of some data is supported. Automated enterprise-wide data discovery/inventory is not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether actual enterprise data objects, not just hosting resources, are discovered and tracked automatically. The STARS checklist reports STARS SSP, PIA, DFDs and database documentation identify SQL data stores and sensitive information types. The documented scope is the basis for a Traditional working placement; a higher level is not established by the current record. Documented manual identification of some data is supported. Automated enterprise-wide data discovery/inventory is not established. Next, sTARS data owner: check actual data catalog and automated discovery coverage.

</details>

### Data Categorization

**What CISA is asking:** whether data has defined classifications and consistently applied or automated labels.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC lists PII/privacy protection and an identity-assurance crosswalk, without a documented data classification/labeling system.
- **Decision:** No defendable level established yet. Handling protected data does not demonstrate a defined data categorization strategy or automatically applied labels.
- **Need:** Data/privacy owner: provide category taxonomy, labeling tools, and enforcement rules.
- **Source (direct checklist excerpt):** *PII Storage and Protection* : “All PII on the Azure NAC subscription is fully protected and encrypted.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC lists PII/privacy protection and an identity-assurance crosswalk, without a documented data classification/labeling system. Handling protected data does not demonstrate a defined data categorization strategy or automatically applied labels.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data has defined classifications and consistently applied or automated labels. The NAC checklist reports NAC lists PII/privacy protection and an identity-assurance crosswalk, without a documented data classification/labeling system. It does not yet establish the specific stage behavior. Handling protected data does not demonstrate a defined data categorization strategy or automatically applied labels. Next, data/privacy owner: provide category taxonomy, labeling tools, and enforcement rules.

</details>

#### STARS | **<u>TRADITIONAL</u>**

- **Found:** STARS PIA identifies PII and business/financial data types plus associated handling requirements.
- **Decision:** Basic categorization is documented; uniform labeling, automated enforcement and enterprise-wide taxonomy are not.
- **Need:** Privacy/data owner: confirm data categories and any enforced labels/classification workflow.
- **Source (direct checklist excerpt):** *Change Control Board / Privacy Impact Assessment* : “STARS collects the name, address, applicant's social security number, birth date”

**Excel-ready notes**

> <strong><u>TRADITIONAL</u></strong>
>
> STARS PIA identifies PII and business/financial data types plus associated handling requirements. Basic categorization is documented; uniform labeling, automated enforcement and enterprise-wide taxonomy are not.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data has defined classifications and consistently applied or automated labels. The STARS checklist reports STARS PIA identifies PII and business/financial data types plus associated handling requirements. The documented scope is the basis for a Traditional working placement; a higher level is not established by the current record. Basic categorization is documented; uniform labeling, automated enforcement and enterprise-wide taxonomy are not. Next, privacy/data owner: confirm data categories and any enforced labels/classification workflow.

</details>

### Data Availability

**What CISA is asking:** whether data has backups, highly available access and dynamic availability based on user/entity need.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC uses Azure-managed databases/storage and lists a Database Backup requirement.
- **Decision:** No defendable level established yet. Managed services may offer availability/backup, but configured redundancy, historical-data availability and actual backup/restore coverage are not proved.
- **Need:** Azure/data owner: inspect redundancy/geo-replication, backup policy, restore tests and actual RPO/RTO.
- **Source (direct checklist excerpt):** *Database Backup* : “Geo-redundant backup should be enabled for PaaS database instances” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC uses Azure-managed databases/storage and lists a Database Backup requirement. Managed services may offer availability/backup, but configured redundancy, historical-data availability and actual backup/restore coverage are not proved.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data has backups, highly available access and dynamic availability based on user/entity need. The NAC checklist reports NAC uses Azure-managed databases/storage and lists a Database Backup requirement. It does not yet establish the specific stage behavior. Managed services may offer availability/backup, but configured redundancy, historical-data availability and actual backup/restore coverage are not proved. Next, azure/data owner: inspect redundancy/geo-replication, backup policy, restore tests and actual RPO/RTO.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS contingency material describes scheduled backups, offsite storage/DR, recovery objectives and clustered application components.
- **Decision:** Offsite backups and some redundancy are documented. Highly available data stores supporting most data and dynamic historical access are not established.
- **Need:** DISC/data owner: confirm database HA architecture and restore-test outcomes.
- **Source (direct checklist excerpt):** *Static Application Security Testing / Contingency Plan implementation narrative* : “FNS leverages services provided by DISC to conduct backups of user-level and system-level information”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS contingency material describes scheduled backups, offsite storage/DR, recovery objectives and clustered application components. Offsite backups and some redundancy are documented. Highly available data stores supporting most data and dynamic historical access are not established.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data has backups, highly available access and dynamic availability based on user/entity need. The STARS checklist reports STARS contingency material describes scheduled backups, offsite storage/DR, recovery objectives and clustered application components. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Offsite backups and some redundancy are documented. Highly available data stores supporting most data and dynamic historical access are not established. Next, dISC/data owner: confirm database HA architecture and restore-test outcomes.

</details>

### Data Access

**What CISA is asking:** whether data access is automatically least-privilege and responsive to identity, device, data and time attributes.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC cites Azure AD, SSO, private endpoints and database access protections.
- **Decision:** No defendable level established yet. These do not establish automated least-privilege controls for data across the enterprise or identity/device/data-context authorization.
- **Need:** Data/ICAM/Azure: test data-plane roles, access approvals, expiration, and contextual conditions.
- **Source (direct checklist excerpt):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC cites Azure AD, SSO, private endpoints and database access protections. These do not establish automated least-privilege controls for data across the enterprise or identity/device/data-context authorization.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data access is automatically least-privilege and responsive to identity, device, data and time attributes. The NAC checklist reports NAC cites Azure AD, SSO, private endpoints and database access protections. It does not yet establish the specific stage behavior. These do not establish automated least-privilege controls for data across the enterprise or identity/device/data-context authorization. Next, data/ICAM/Azure: test data-plane roles, access approvals, expiration, and contextual conditions.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS says data access is role-based, production SQL accounts are limited to DBAs/support and privileged access needs approval.
- **Decision:** No defendable level established yet. Least-privilege restrictions exist, but the documented mechanics do not establish the model's automated enterprise-wide controls or risk/contextual data authorization.
- **Need:** STARS data/ICAM: verify actual data access entitlements, automated reviews, and conditions.
- **Source (direct checklist excerpt):** *Cloud Platform Hardening* : “There are no end-user accounts on the Production STARS SQL Servers.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS says data access is role-based, production SQL accounts are limited to DBAs/support and privileged access needs approval. Least-privilege restrictions exist, but the documented mechanics do not establish the model's automated enterprise-wide controls or risk/contextual data authorization.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data access is automatically least-privilege and responsive to identity, device, data and time attributes. The STARS checklist reports STARS says data access is role-based, production SQL accounts are limited to DBAs/support and privileged access needs approval. It does not yet establish the specific stage behavior. Least-privilege restrictions exist, but the documented mechanics do not establish the model's automated enterprise-wide controls or risk/contextual data authorization. Next, sTARS data/ICAM: verify actual data access entitlements, automated reviews, and conditions.

</details>

### Data Encryption

**What CISA is asking:** whether applicable data is encrypted in transit, at rest and, where possible, in use with governed keys.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC's Encryption in Transit row is Fully Implemented; the Encryption at Rest row is marked Planned but its narrative says databases/storage accounts are encrypted using Microsoft-managed keys.
- **Decision:** Encryption methods are described, supporting an Initial working level, but the Planned/status discrepancy needs reconciliation and all data flows/keys must be scoped before Advanced.
- **Need:** Azure/data owner: verify encryption settings for every store/connection, key management and document why At Rest status says Planned.
- **Source (direct checklist excerpt):** *Encryption at Rest* : “All databases and storage accounts were confirmed to be configured for encryption at rest.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC's Encryption in Transit row is Fully Implemented; the Encryption at Rest row is marked Planned but its narrative says databases/storage accounts are encrypted using Microsoft-managed keys. Encryption methods are described, supporting an Initial working level, but the Planned/status discrepancy needs reconciliation and all data flows/keys must be scoped before Advanced.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether applicable data is encrypted in transit, at rest and, where possible, in use with governed keys. The NAC checklist reports NAC's Encryption in Transit row is Fully Implemented; the Encryption at Rest row is marked Planned but its narrative says databases/storage accounts are encrypted using Microsoft-managed keys. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Encryption methods are described, supporting an Initial working level, but the Planned/status discrepancy needs reconciliation and all data flows/keys must be scoped before Advanced. Next, azure/data owner: verify encryption settings for every store/connection, key management and document why At Rest status says Planned.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS narrative says PII/SQL data is encrypted; dedicated Encryption at Rest is marked Not Applicable and Encryption in Transit Partially Implemented.
- **Decision:** No defendable level established yet. These conflicts prevent asserting complete encryption of applicable stores and data paths at any particular CISA level.
- **Need:** DISC/data owner: reconcile statuses and enumerate database/file/backup encryption and internal data transports.
- **Source (direct checklist excerpt):** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS narrative says PII/SQL data is encrypted; dedicated Encryption at Rest is marked Not Applicable and Encryption in Transit Partially Implemented. These conflicts prevent asserting complete encryption of applicable stores and data paths at any particular CISA level.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether applicable data is encrypted in transit, at rest and, where possible, in use with governed keys. The STARS checklist reports STARS narrative says PII/SQL data is encrypted; dedicated Encryption at Rest is marked Not Applicable and Encryption in Transit Partially Implemented. It does not yet establish the specific stage behavior. These conflicts prevent asserting complete encryption of applicable stores and data paths at any particular CISA level. Next, dISC/data owner: reconcile statuses and enumerate database/file/backup encryption and internal data transports.

</details>

### Visibility and Analytics

**What CISA is asking:** whether data access, usage, categorization and risk are visible and correlated.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC forwards cloud/application/database-related logs to Splunk, with Azure Defender configuration visibility.
- **Decision:** No defendable level established yet. CISA data analytics asks for visibility into data inventory, categorization, access attempts and usage across lifecycle. Application logging alone does not demonstrate that.
- **Need:** Data/SOC: enumerate data access, classification and database audit signals and correlations.
- **Source (direct checklist excerpt):** *Application Audit Logging / Database Audit Logging* : “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC forwards cloud/application/database-related logs to Splunk, with Azure Defender configuration visibility. CISA data analytics asks for visibility into data inventory, categorization, access attempts and usage across lifecycle. Application logging alone does not demonstrate that.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data access, usage, categorization and risk are visible and correlated. The NAC checklist reports NAC forwards cloud/application/database-related logs to Splunk, with Azure Defender configuration visibility. It does not yet establish the specific stage behavior. CISA data analytics asks for visibility into data inventory, categorization, access attempts and usage across lifecycle. Application logging alone does not demonstrate that. Next, data/SOC: enumerate data access, classification and database audit signals and correlations.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS logs SQL/application events and forwards some telemetry to Splunk, but notes some database events remain local/not routinely reviewed.
- **Decision:** No defendable level established yet. The degree of data access/usage monitoring and any automated correlation or prediction cannot be established with these gaps.
- **Need:** DISC/DBA/SOC: inventory source events, local-only SQL logs, review cadence and forwarded data-access detections.
- **Source (direct checklist excerpt):** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS logs SQL/application events and forwards some telemetry to Splunk, but notes some database events remain local/not routinely reviewed. The degree of data access/usage monitoring and any automated correlation or prediction cannot be established with these gaps.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data access, usage, categorization and risk are visible and correlated. The STARS checklist reports STARS logs SQL/application events and forwards some telemetry to Splunk, but notes some database events remain local/not routinely reviewed. It does not yet establish the specific stage behavior. The degree of data access/usage monitoring and any automated correlation or prediction cannot be established with these gaps. Next, dISC/DBA/SOC: inventory source events, local-only SQL logs, review cadence and forwarded data-access detections.

</details>

### Automation and Orchestration

**What CISA is asking:** whether enterprise data policies automate the complete data security lifecycle.

#### NAC | **<u>UNKNOWN</u>**

- **Found:** NAC benefits from managed Azure services and platform security logging/encryption.
- **Decision:** No defendable level established yet. Platform-managed encryption and backups are not evidence of automated agency data-lifecycle security policies, data access remediation or labeling.
- **Need:** Data governance/Azure: show automated classification, DLP, retention, lifecycle and policy-remediation workflows.
- **Source (direct checklist excerpt):** *Encryption at Rest* : “All databases and storage accounts were confirmed to be configured for encryption at rest.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> NAC benefits from managed Azure services and platform security logging/encryption. Platform-managed encryption and backups are not evidence of automated agency data-lifecycle security policies, data access remediation or labeling.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether enterprise data policies automate the complete data security lifecycle. The NAC checklist reports NAC benefits from managed Azure services and platform security logging/encryption. It does not yet establish the specific stage behavior. Platform-managed encryption and backups are not evidence of automated agency data-lifecycle security policies, data access remediation or labeling. Next, data governance/Azure: show automated classification, DLP, retention, lifecycle and policy-remediation workflows.

</details>

#### STARS | **<u>UNKNOWN</u>**

- **Found:** STARS lists enterprise backup, scanning, and central logging.
- **Decision:** No defendable level established yet. These are supporting processes, not proof of automated data security lifecycle management across the enterprise.
- **Need:** DISC/data governance: identify data-retention, DLP, labeling and automated policy-action mechanisms.
- **Source (direct checklist excerpt):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready notes**

> <strong><u>UNKNOWN</u></strong>
>
> STARS lists enterprise backup, scanning, and central logging. These are supporting processes, not proof of automated data security lifecycle management across the enterprise.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether enterprise data policies automate the complete data security lifecycle. The STARS checklist reports STARS lists enterprise backup, scanning, and central logging. It does not yet establish the specific stage behavior. These are supporting processes, not proof of automated data security lifecycle management across the enterprise. Next, dISC/data governance: identify data-retention, DLP, labeling and automated policy-action mechanisms.

</details>

### Governance

**What CISA is asking:** whether data lifecycle policy is documented, consistently enforced and dynamically updated.

#### NAC | **<u>INITIAL</u>**

- **Found:** NAC has privacy/security requirements, SSP/CM Plan and application/data protection controls.
- **Decision:** Defined high-level policies are documented; automatic enforcement across the full data lifecycle is not.
- **Need:** Data governance owner: verify policy coverage, exception approvals and automated enforcement.
- **Source (direct checklist excerpt):** *PII Storage and Protection* : “All PII on the Azure NAC subscription is fully protected and encrypted.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> NAC has privacy/security requirements, SSP/CM Plan and application/data protection controls. Defined high-level policies are documented; automatic enforcement across the full data lifecycle is not.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data lifecycle policy is documented, consistently enforced and dynamically updated. The NAC checklist reports NAC has privacy/security requirements, SSP/CM Plan and application/data protection controls. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. Defined high-level policies are documented; automatic enforcement across the full data lifecycle is not. Next, data governance owner: verify policy coverage, exception approvals and automated enforcement.

</details>

#### STARS | **<u>INITIAL</u>**

- **Found:** STARS has a PIA, SSP, Access Control and Audit SOPs, and backup/security requirements.
- **Decision:** The application documents data governance policy; unified and dynamic enterprise-wide data policy enforcement is unverified.
- **Need:** Privacy/data owner: produce policy mappings, periodic reviews and automated enforcement evidence.
- **Source (direct checklist excerpt):** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

**Excel-ready notes**

> <strong><u>INITIAL</u></strong>
>
> STARS has a PIA, SSP, Access Control and Audit SOPs, and backup/security requirements. The application documents data governance policy; unified and dynamic enterprise-wide data policy enforcement is unverified.

<details>
<summary><strong>Walkthrough for manager review</strong></summary>

The CISA function measures whether data lifecycle policy is documented, consistently enforced and dynamically updated. The STARS checklist reports STARS has a PIA, SSP, Access Control and Audit SOPs, and backup/security requirements. The documented scope is the basis for an Initial working placement; a higher level is not established by the current record. The application documents data governance policy; unified and dynamic enterprise-wide data policy enforcement is unverified. Next, privacy/data owner: produce policy mappings, periodic reviews and automated enforcement evidence.

</details>

---

## Team-call questions

Start with the questions that most directly change the maturity decision. Record **owner, evidence location, environment, applicable population, verification date, and any exceptions** during the call.

### ICAM, identity and access (first 10 minutes)

- [ ] For **NAC and STARS**, which identity populations use PIV/FIDO2 or other phishing-resistant MFA? Are external users and service identities included? What exceptions exist?
- [ ] Which **human, local Linux/Windows, SQL, service and application stores** exist for each system? Is FNS Common DB authorization data or a separate credential store?
- [ ] Are sign-in/user-risk scores evaluated and used to step up, block or revoke app access? Can an owner demonstrate a representative policy?
- [ ] Does automated HR deactivation actually disable **STARS application roles, administrator access and service identities**, not only EAD sign-in?
- [ ] Do access approvals expire automatically, and can privileged access be requested through PIM/JIT/JEA? Are access reviews automated?

### Azure, NAC security and application team (next 10 minutes)

- [ ] In **Defender and Azure Policy**, can we show policy scope, compliant/noncompliant resources, exceptions and automated remediation rather than only available recommendations?
- [ ] Which resources are actually covered by Defender plans, and what automated threat response or isolation is enabled?
- [ ] Does an Entra Conditional Access policy **target NAC** and require managed/compliant devices or use real-time device risk? Can sign-in logs verify its enforcement?
- [ ] Can we show NAC Azure networking, the actual WAF association including APIM exceptions, private endpoint configuration and access paths?
- [ ] Can we verify SAST/DAST jobs run on the stated schedule/commit triggers and identify which releases are blocked by findings?
- [ ] Can we reconcile **NAC Encryption at Rest: Planned** against the text stating databases/storage are encrypted, and identify redundancy/backup configuration?

### DISC/CEC, STARS infrastructure and SOC (next 10 minutes)

- [ ] Which STARS Windows/Linux hosts have **Tanium, Defender, Tenable/Nessus**? Which Linux hosts require manual patching, and why?
- [ ] What is the patch process per host type? Which steps are automated, manual, or exception-based?
- [ ] Does the DISC/CEC infrastructure automatically isolate/remediate a noncompliant server, or only alert and open tickets?
- [ ] Which STARS/enterprise device characteristic is actually evaluated at resource access time? Is it **verified** and risk-responsive?
- [ ] Which STARS WAF, network IDS, firewall and Splunk sources are present? Which remain in the DISC environment and are unavailable to FNA?
- [ ] Can DISC reconcile STARS **Encryption in Transit: Partially Implemented**, internal AJP/8009 protection, and **Encryption at Rest: Not Applicable** against claims of encrypted PII?
- [ ] Which STARS SQL audit events stay local, and which reach Splunk? Who reviews the local-only events?

### Workload delivery, procurement and data governance (final 10 minutes)

- [ ] For Legacy STARS and STARS 3.0 separately, how are SonarQube/Invicti triggered, and do deployment gates exist?
- [ ] Do procurement and supply-chain teams maintain a current software/vendor inventory, risk assessments, baseline requirements and third-party approvals applicable to NAC/STARS?
- [ ] Are data objects classified and labeled, or are only Azure resources/database systems inventoried? Is Purview/equivalent deployed?
- [ ] Which data stores have tested backups, redundancy, recovery objectives, access logs and automated data lifecycle rules?

## Evidence priorities to bring to the next review

1. **NAC:** Azure Policy compliance export, Defender resource coverage and recommendations, Entra Conditional Access and sign-in evidence (if authorized), networking diagram, current SonarQube/Invicti runs.
2. **STARS:** ICAM device-posture and deprovisioning evidence, host/agent inventory by OS, patch exception list, current DMZ/WAF diagram, encrypted-transport matrix, SQL-to-Splunk logging matrix.
3. **Both:** Access approval and expiry process, supplier/software inventory, data categorization policy and the latest documented enterprise control inheritance matrix.

## Traceability and caution

- This document maps the security-engineering checklist narrative to CISA ZTMM v2 functions. Some same excerpts appear under more than one function because one documented control is relevant to several capabilities. The **Decision** and **Need** explain why that does not automatically support every maturity characteristic.
- If a Source excerpt is **requirement only**, it identifies the row used for investigation and is explicitly **not evidence of implementation**.
- STARS source narratives contain internal inconsistencies, including encryption control statuses, least privilege and endpoint AV applicability, and Legacy STARS SAST/CI/CD history. Those are open validation items, not claims that the control is absent.
- Confirm checklist quotations against the latest workbook before using them in an external audit or formal attestation; these are transcribed short excerpts from the provided screenshots. Quotes do not replace reviewing complete artifacts and date-scoped enterprise evidence.

**Audit index:** 37 functions, 74 NAC/STARS evaluations. Working placement counts: Unknown: 38; Traditional: 2; Initial: 32; Advanced: 2; Optimal: 0.