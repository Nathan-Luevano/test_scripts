# NAC and STARS: Enterprise-Aware Zero Trust Maturity Review

> **Manager working draft | 8 October 2026 | CISA Zero Trust Maturity Model v2**

**Assessment posture:** This is the **preliminary best-fit baseline from the working session**, not an assertion that every level is technically verified. It incorporates the team's earlier cross-application calibration, actual checklist statements and documented inherited enterprise controls. We preserve open validation questions rather than automatically downgrading to Initial or Unknown because one CISA attribute has not been independently inspected.

**Primary framework:** [CISA Zero Trust Maturity Model v2, Tables 2-6](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf). The checklist quotes below are short excerpts transcribed from NAC and STARS security-engineering checklists; quotation accuracy and source currency should be checked against the source workbook for formal audit use.

## How to use this draft

1. **Maturity:** Starting green-cell level proposed for manager calibration: Initial, Advanced or Optimal. Each rating is **provisional** until the responsible owner validates any identified assumption.
2. **Found:** What the application checklist actually describes. No tool's advertised features are treated as proof the feature is enabled.
3. **Decision:** Why the capability is a best fit for the proposed CISA level in the **enterprise-plus-application** environment; where the level exceeds directly observed evidence, the gap is called out.
4. **Need:** The targeted confirmation required to finalize, retain, raise or lower the preliminary level.
5. **Source:** Quoted checklist wording with the named security requirement. A row containing only a requirement is explicitly marked as such.
6. **Excel-ready note:** Factual, neutral wording without 'I chose this because'. Keep this in NAC Notes or STARS Notes; place the maturity level in separate NAC/STARS level cells.
7. **Meeting walkthrough:** What the criterion asks, what we have, what is inherited, and what stops us confirming a higher level.

**Important:** Azure PaaS or DISC hosting changes which team owns a control, not the definition of the CISA level. The meeting's 'no further application-level improvement possible' logic may justify considering the architectural ceiling, but it must be discussed explicitly, especially for NAC Optimal ratings; it does not prove live device-risk decisions, continuous remediation or other CISA requirements.

## Navigation

- [Summary ratings](#summary-ratings)
- [Identity](#identity)
- [Devices](#devices)
- [Networks](#networks)
- [Applications and Workloads](#applications-and-workloads)
- [Data](#data)
- [Questions for the team call](#questions-for-the-team-call)

## Summary ratings

| Pillar | CISA function | NAC working level | STARS working level |
|---|---|---|---|
| Identity | Authentication | **Initial** | **Initial** |
| Identity | Identity Stores | **Optimal** | **Advanced** |
| Identity | Risk Assessments | **Advanced** | **Advanced** |
| Identity | Access Management | **Advanced** | **Advanced** |
| Identity | Visibility and Analytics | **Advanced** | **Advanced** |
| Identity | Automation and Orchestration | **Advanced** | **Advanced** |
| Identity | Governance | **Advanced** | **Advanced** |
| Devices | Policy Enforcement and Compliance Monitoring | **Optimal** | **Advanced** |
| Devices | Asset and Supply Chain Risk Management | **Initial** | **Initial** |
| Devices | Resource Access | **Optimal** | **Advanced** |
| Devices | Device Threat Protection | **Optimal** | **Advanced** |
| Devices | Visibility and Analytics | **Advanced** | **Advanced** |
| Devices | Automation and Orchestration | **Advanced** | **Advanced** |
| Devices | Governance | **Advanced** | **Advanced** |
| Networks | Network Segmentation | **Advanced** | **Initial** |
| Networks | Network Traffic Management | **Initial** | **Initial** |
| Networks | Traffic Encryption | **Advanced** | **Initial** |
| Networks | Network Resilience | **Advanced** | **Advanced** |
| Networks | Visibility and Analytics | **Advanced** | **Advanced** |
| Networks | Automation and Orchestration | **Advanced** | **Advanced** |
| Networks | Governance | **Advanced** | **Advanced** |
| Applications and Workloads | Application Access | **Advanced** | **Advanced** |
| Applications and Workloads | Application Threat Protections | **Advanced** | **Advanced** |
| Applications and Workloads | Accessible Applications | **Advanced** | **Advanced** |
| Applications and Workloads | Secure Application Development and Deployment Workflow | **Advanced** | **Initial** |
| Applications and Workloads | Application Security Testing | **Optimal** | **Advanced** |
| Applications and Workloads | Visibility and Analytics | **Advanced** | **Advanced** |
| Applications and Workloads | Automation and Orchestration | **Advanced** | **Advanced** |
| Applications and Workloads | Governance | **Advanced** | **Advanced** |
| Data | Data Inventory Management | **Initial** | **Initial** |
| Data | Data Categorization | **Initial** | **Initial** |
| Data | Data Availability | **Advanced** | **Advanced** |
| Data | Data Access | **Initial** | **Initial** |
| Data | Data Encryption | **Advanced** | **Initial** |
| Data | Visibility and Analytics | **Advanced** | **Initial** |
| Data | Automation and Orchestration | **Advanced** | **Advanced** |
| Data | Governance | **Advanced** | **Advanced** |

**Review principle:** These are the levels the team can begin discussing now. A provisional Advanced/Optimal is not validated by a checklist status of 'Fully Implemented' alone. In particular, **NAC Device Resource Access Optimal** and **NAC PaaS Device Policy/Threat Optimal** are **manager-calibration hypotheses** requiring specific technical confirmation. Do not present them as proven.

---

## Detailed rationale and Excel notes

## Identity

### Authentication

**What this function asks:** whether all applicable users and service identities have phishing-resistant MFA, and whether the identity is revalidated after sign-in.

#### NAC | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** The NAC checklist's SSO for Cloud Access and MFA entries describe Azure AD/CEC eAuthentication integration and PIV-based access.
- **Decision:** NAC uses Azure AD/CEC eAuthentication SSO with PIV for applicable internal access. Phishing-resistant MFA for every applicable user and ongoing identity revalidation are unconfirmed.
- **Need:** Confirm production sign-in methods, exceptions, external users, and service identities with ICAM.
- **Source (checklist quotation):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> NAC uses Azure AD/CEC eAuthentication SSO with PIV for applicable internal access.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether all applicable users and service identities have phishing-resistant MFA, and whether the identity is revalidated after sign-in.

**Documented foundation:** The NAC checklist's SSO for Cloud Access and MFA entries describe Azure AD/CEC eAuthentication integration and PIV-based access.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. NAC uses Azure AD/CEC eAuthentication SSO with PIV for applicable internal access.

**Limit / why not treat the next level as verified:** Phishing-resistant MFA for every applicable user and ongoing identity revalidation are unconfirmed.

**Owner question:** Confirm production sign-in methods, exceptions, external users, and service identities with ICAM.

**Supporting source:** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS describes EAD, USDA eAuthentication, PIV/LincPass, and a temporary username/password route for users awaiting LincPass.
- **Decision:** STARS uses EAD, USDA eAuthentication and PIV/LincPass for applicable users; some credential exceptions are described. Universal phishing-resistant MFA for external, temporary and other applicable users is unconfirmed.
- **Need:** Obtain an ICAM mapping of each user population and its enforced authenticator.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “Identification and authentication for STARS is implemented by the USDA Client Experience Center (CEC) Enterprise Active Directory (EAD).”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS uses EAD, USDA eAuthentication and PIV/LincPass for applicable users; some credential exceptions are described.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether all applicable users and service identities have phishing-resistant MFA, and whether the identity is revalidated after sign-in.

**Documented foundation:** STARS describes EAD, USDA eAuthentication, PIV/LincPass, and a temporary username/password route for users awaiting LincPass.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS uses EAD, USDA eAuthentication and PIV/LincPass for applicable users; some credential exceptions are described.

**Limit / why not treat the next level as verified:** Universal phishing-resistant MFA for external, temporary and other applicable users is unconfirmed.

**Owner question:** Obtain an ICAM mapping of each user population and its enforced authenticator.

**Supporting source:** *Cloud Platform Hardening* : “Identification and authentication for STARS is implemented by the USDA Client Experience Center (CEC) Enterprise Active Directory (EAD).”

</details>

### Identity Stores

**What this function asks:** which directories and local credential stores exist, and how identities are consolidated and reconciled.

#### NAC | <u>**OPTIMAL**</u>

- **Maturity level:** **Optimal**, preliminary best-fit.
- **Found:** NAC authentication is federated through enterprise Azure AD and CEC/eAuth as described in the checklist. The remaining local/service identity inventory is not documented.
- **Decision:** NAC primarily uses enterprise Azure AD/CEC identity services for SSO instead of a separately documented NAC credential system. Provisional architecture-based ceiling: local, SQL, API and service identity inventories have not been validated.
- **Need:** Inventory human, application, service, and database identities; confirm identity authority and synchronization.
- **Source (checklist quotation):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready note**

> **<u>OPTIMAL</u>**
>
> NAC primarily uses enterprise Azure AD/CEC identity services for SSO instead of a separately documented NAC credential system. **Validation dependency:** Provisional architecture-based ceiling: local, SQL, API and service identity inventories have not been validated.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** which directories and local credential stores exist, and how identities are consolidated and reconciled.

**Documented foundation:** NAC authentication is federated through enterprise Azure AD and CEC/eAuth as described in the checklist. The remaining local/service identity inventory is not documented.

**Enterprise-aware interpretation:** The Optimal level is a **working best fit** in the system plus inherited enterprise environment. NAC primarily uses enterprise Azure AD/CEC identity services for SSO instead of a separately documented NAC credential system.

**Limit / why not treat the next level as verified:** Provisional architecture-based ceiling: local, SQL, API and service identity inventories have not been validated.

**Owner question:** Inventory human, application, service, and database identities; confirm identity authority and synchronization.

**Supporting source:** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS authenticates through EAD/eAuthentication/ICAM and maintains application roles in the FNS Common DB.
- **Decision:** STARS authentication is enterprise-managed through EAD/eAuthentication/ICAM, with application authorizations held in FNS Common DB. Potential local Linux, database and service credentials prevent confirming enterprise-wide integration at Optimal.
- **Need:** Ask DISC and the application team which local accounts and authoritative stores exist and how they synchronize.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS authentication is enterprise-managed through EAD/eAuthentication/ICAM, with application authorizations held in FNS Common DB. **Validation dependency:** Potential local Linux, database and service credentials prevent confirming enterprise-wide integration at Optimal.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** which directories and local credential stores exist, and how identities are consolidated and reconciled.

**Documented foundation:** STARS authenticates through EAD/eAuthentication/ICAM and maintains application roles in the FNS Common DB.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS authentication is enterprise-managed through EAD/eAuthentication/ICAM, with application authorizations held in FNS Common DB.

**Limit / why not treat the next level as verified:** Potential local Linux, database and service credentials prevent confirming enterprise-wide integration at Optimal.

**Owner question:** Ask DISC and the application team which local accounts and authoritative stores exist and how they synchronize.

**Supporting source:** *Cloud Platform Hardening* : “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

</details>

### Risk Assessments

**What this function asks:** whether identity risk is determined manually, by automated signals, or continuously and whether it changes access.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC references a digital identity crosswalk and IAL/AAL determination in Identity Risk Profile.
- **Decision:** NAC has documented digital identity assurance evaluation and enterprise-managed identity/authentication services, providing a basis for centrally administered identity risk controls. Whether dynamic identity-risk signals directly change NAC access decisions remains with ICAM.
- **Need:** Obtain risk policy configuration, sign-in/user-risk detections, and enforcement evidence from ICAM/Entra.
- **Source (checklist quotation):** *Identity Risk Profile / Attribute Visibility/Analytics* : “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC has documented digital identity assurance evaluation and enterprise-managed identity/authentication services, providing a basis for centrally administered identity risk controls. **Validation dependency:** Whether dynamic identity-risk signals directly change NAC access decisions remains with ICAM.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether identity risk is determined manually, by automated signals, or continuously and whether it changes access.

**Documented foundation:** NAC references a digital identity crosswalk and IAL/AAL determination in Identity Risk Profile.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC has documented digital identity assurance evaluation and enterprise-managed identity/authentication services, providing a basis for centrally administered identity risk controls.

**Limit / why not treat the next level as verified:** Whether dynamic identity-risk signals directly change NAC access decisions remains with ICAM.

**Owner question:** Obtain risk policy configuration, sign-in/user-risk detections, and enforcement evidence from ICAM/Entra.

**Supporting source:** *Identity Risk Profile / Attribute Visibility/Analytics* : “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS documents IAL2/AAL2 and inherited ICAM identity proofing requirements.
- **Decision:** STARS uses documented IAL2/AAL2 assessments and inherits authentication/identity assurance through ICAM. IAL/AAL is not itself behavioral risk scoring; ongoing risk evaluations and responsive policies require ICAM confirmation.
- **Need:** Ask ICAM whether STARS access consumes user/sign-in risk and what action follows a risk event.
- **Source (checklist quotation):** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS uses documented IAL2/AAL2 assessments and inherits authentication/identity assurance through ICAM. **Validation dependency:** IAL/AAL is not itself behavioral risk scoring; ongoing risk evaluations and responsive policies require ICAM confirmation.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether identity risk is determined manually, by automated signals, or continuously and whether it changes access.

**Documented foundation:** STARS documents IAL2/AAL2 and inherited ICAM identity proofing requirements.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS uses documented IAL2/AAL2 assessments and inherits authentication/identity assurance through ICAM.

**Limit / why not treat the next level as verified:** IAL/AAL is not itself behavioral risk scoring; ongoing risk evaluations and responsive policies require ICAM confirmation.

**Owner question:** Ask ICAM whether STARS access consumes user/sign-in risk and what action follows a risk event.

**Supporting source:** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

</details>

### Access Management

**What this function asks:** whether privileged or need-based access is approved per session, reviewed automatically, time-limited, or provisioned JIT/JEA.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC's checklist describes SSO/PIV and says application access will be tested against AC controls.
- **Decision:** NAC SSO and centrally managed authorization controls operate within enterprise identity and application access processes. Evidence for session-specific privileged authorization and just-in-time rights is still needed.
- **Need:** Review actual role assignments, approval records, expiration, PIM/JIT, and access-review workflows.
- **Source (checklist quotation):** *Least Privilege for IAM* : “NAC application access will be tested as part of the assessment AC controls.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC SSO and centrally managed authorization controls operate within enterprise identity and application access processes.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether privileged or need-based access is approved per session, reviewed automatically, time-limited, or provisioned JIT/JEA.

**Documented foundation:** NAC's checklist describes SSO/PIV and says application access will be tested against AC controls.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC SSO and centrally managed authorization controls operate within enterprise identity and application access processes.

**Limit / why not treat the next level as verified:** Evidence for session-specific privileged authorization and just-in-time rights is still needed.

**Owner question:** Review actual role assignments, approval records, expiration, PIM/JIT, and access-review workflows.

**Supporting source:** *Least Privilege for IAM* : “NAC application access will be tested as part of the assessment AC controls.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS stores application roles in FNS Common DB and requires FNS-574 approval for certain SQL/administrator access.
- **Decision:** STARS stores role-based permissions in FNS Common DB and requires documented FNS-574 approval for restricted administrator/database access. Session-based and automated access expiration or JIT/JEA have not been established.
- **Need:** Ask the access owner for approval, expiry, access-review, and privileged-session evidence.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “Only Database Administrators (DBAs) and support personnel can have an account on the SQL Server.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS stores role-based permissions in FNS Common DB and requires documented FNS-574 approval for restricted administrator/database access.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether privileged or need-based access is approved per session, reviewed automatically, time-limited, or provisioned JIT/JEA.

**Documented foundation:** STARS stores application roles in FNS Common DB and requires FNS-574 approval for certain SQL/administrator access.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS stores role-based permissions in FNS Common DB and requires documented FNS-574 approval for restricted administrator/database access.

**Limit / why not treat the next level as verified:** Session-based and automated access expiration or JIT/JEA have not been established.

**Owner question:** Ask the access owner for approval, expiry, access-review, and privileged-session evidence.

**Supporting source:** *Cloud Platform Hardening* : “Only Database Administrators (DBAs) and support personnel can have an account on the SQL Server.”

</details>

### Visibility and Analytics

**What this function asks:** whether identity-event logs are collected, analyzed, correlated and used to identify behavior anomalies.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC says platform and application logs are forwarded to Splunk and monitored.
- **Decision:** NAC documents Splunk integration, forwarded production logs and real-time analysis, alongside Azure logging. Confirm coverage of identity-event types, behavioral analytics and automated cross-source correlation.
- **Need:** Identify exact Entra sign-in/audit sources in Splunk, analytics rules, and analyst review cadence.
- **Source (checklist quotation):** *Security Information Event Monitoring* : “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC documents Splunk integration, forwarded production logs and real-time analysis, alongside Azure logging.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether identity-event logs are collected, analyzed, correlated and used to identify behavior anomalies.

**Documented foundation:** NAC says platform and application logs are forwarded to Splunk and monitored.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC documents Splunk integration, forwarded production logs and real-time analysis, alongside Azure logging.

**Limit / why not treat the next level as verified:** Confirm coverage of identity-event types, behavioral analytics and automated cross-source correlation.

**Owner question:** Identify exact Entra sign-in/audit sources in Splunk, analytics rules, and analyst review cadence.

**Supporting source:** *Security Information Event Monitoring* : “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS describes relevant audit logs, Splunk forwarding, and recurring reviews of application/security events.
- **Decision:** STARS has user-activity logging, Splunk onboarding and recurring enterprise audit/security monitoring. Complete identity signal coverage and behavior analytics have not been demonstrated.
- **Need:** Validate which identity and privileged-login events reach Splunk and whether identity correlations run.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “All user activity is logged.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS has user-activity logging, Splunk onboarding and recurring enterprise audit/security monitoring.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether identity-event logs are collected, analyzed, correlated and used to identify behavior anomalies.

**Documented foundation:** STARS describes relevant audit logs, Splunk forwarding, and recurring reviews of application/security events.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS has user-activity logging, Splunk onboarding and recurring enterprise audit/security monitoring.

**Limit / why not treat the next level as verified:** Complete identity signal coverage and behavior analytics have not been demonstrated.

**Owner question:** Validate which identity and privileged-login events reach Splunk and whether identity correlations run.

**Supporting source:** *Cloud Platform Hardening* : “All user activity is logged.”

</details>

### Automation and Orchestration

**What this function asks:** what parts of joiner/mover/leaver and privileged/service identity changes are automated across systems.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC inherits authentication enforcement through enterprise SSO, and an Automated Access Revocation requirement is listed.
- **Decision:** NAC inherits centrally managed authentication and identity controls, and the checklist addresses account management and revocation responsibilities. Enterprise lifecycle automation is the working assumption; end-to-end provisioning, revocation and service identities need verification.
- **Need:** Request provisioning/deprovisioning evidence, automatic role removal, service-identity lifecycle and privileged identity workflows.
- **Source (checklist quotation):** *Automated Access Revocation* : “Deprecated accounts are not currently present on the system. NAC is responsible for managing NAC team members.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC inherits centrally managed authentication and identity controls, and the checklist addresses account management and revocation responsibilities. **Validation dependency:** Enterprise lifecycle automation is the working assumption; end-to-end provisioning, revocation and service identities need verification.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** what parts of joiner/mover/leaver and privileged/service identity changes are automated across systems.

**Documented foundation:** NAC inherits authentication enforcement through enterprise SSO, and an Automated Access Revocation requirement is listed.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC inherits centrally managed authentication and identity controls, and the checklist addresses account management and revocation responsibilities.

**Limit / why not treat the next level as verified:** Enterprise lifecycle automation is the working assumption; end-to-end provisioning, revocation and service identities need verification.

**Owner question:** Request provisioning/deprovisioning evidence, automatic role removal, service-identity lifecycle and privileged identity workflows.

**Supporting source:** *Automated Access Revocation* : “Deprecated accounts are not currently present on the system. NAC is responsible for managing NAC team members.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS states enterprise EAD account controls integrate with USDA HR and can automatically disable accounts at termination.
- **Decision:** STARS describes EAD/ICAM account management and HR-linked automatic account disablement after personnel termination. Whether STARS-specific roles, privileged access and service identities also close automatically is unverified.
- **Need:** Check whether HR disablement removes STARS roles and SQL/service access automatically and when.
- **Source (checklist quotation):** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS describes EAD/ICAM account management and HR-linked automatic account disablement after personnel termination. **Validation dependency:** Whether STARS-specific roles, privileged access and service identities also close automatically is unverified.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** what parts of joiner/mover/leaver and privileged/service identity changes are automated across systems.

**Documented foundation:** STARS states enterprise EAD account controls integrate with USDA HR and can automatically disable accounts at termination.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS describes EAD/ICAM account management and HR-linked automatic account disablement after personnel termination.

**Limit / why not treat the next level as verified:** Whether STARS-specific roles, privileged access and service identities also close automatically is unverified.

**Owner question:** Check whether HR disablement removes STARS roles and SQL/service access automatically and when.

**Supporting source:** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

</details>

### Governance

**What this function asks:** whether identity policy is formally defined, periodically refreshed and automatically enforced across the enterprise.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC cites Azure AD/SSO and documented NAC SSP/CM Plan/access-control requirements.
- **Decision:** NAC identity and access are subject to enterprise SSO, documented access requirements, SSP/CM governance and engineering review. Extent of automatic enterprise identity-policy updates and continuous enforcement needs confirmation.
- **Need:** Request governing IAM policies and dated evidence of review, exception management, and update automation.
- **Source (checklist quotation):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC identity and access are subject to enterprise SSO, documented access requirements, SSP/CM governance and engineering review.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether identity policy is formally defined, periodically refreshed and automatically enforced across the enterprise.

**Documented foundation:** NAC cites Azure AD/SSO and documented NAC SSP/CM Plan/access-control requirements.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC identity and access are subject to enterprise SSO, documented access requirements, SSP/CM governance and engineering review.

**Limit / why not treat the next level as verified:** Extent of automatic enterprise identity-policy updates and continuous enforcement needs confirmation.

**Owner question:** Request governing IAM policies and dated evidence of review, exception management, and update automation.

**Supporting source:** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS has an Access Control SOP, Digital Identity Assessment Forms, roles, least privilege narratives, and FNS-574 approval.
- **Decision:** STARS has ICAM inheritance, an Access Control SOP, identity assurance documents, assigned roles and formal privileged approvals. The cadence and automation of enterprise-wide identity-policy review and enforcement require confirmation.
- **Need:** Check review dates, enforcement scope and central ICAM governance automation.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “submitting FNS-574 Form and approved by the FNS Authorizing Official”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS has ICAM inheritance, an Access Control SOP, identity assurance documents, assigned roles and formal privileged approvals.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether identity policy is formally defined, periodically refreshed and automatically enforced across the enterprise.

**Documented foundation:** STARS has an Access Control SOP, Digital Identity Assessment Forms, roles, least privilege narratives, and FNS-574 approval.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS has ICAM inheritance, an Access Control SOP, identity assurance documents, assigned roles and formal privileged approvals.

**Limit / why not treat the next level as verified:** The cadence and automation of enterprise-wide identity-policy review and enforcement require confirmation.

**Owner question:** Check review dates, enforcement scope and central ICAM governance automation.

**Supporting source:** *Cloud Platform Hardening* : “submitting FNS-574 Form and approved by the FNS Authorizing Official”

</details>

## Devices

### Policy Enforcement and Compliance Monitoring

**What this function asks:** whether verified device or virtual-asset compliance is used at access time and enforced during the full lifecycle.

#### NAC | <u>**OPTIMAL**</u>

- **Maturity level:** **Optimal**, preliminary best-fit.
- **Found:** NAC is Azure PaaS; the checklist reports Defender findings and some unhealthy cloud configurations.
- **Decision:** NAC uses Azure PaaS with Defender configuration findings and cloud resource controls, where provider-managed resources replace conventional endpoint hosts. Optimal is a provisional PaaS best-fit, contingent on continuous verified compliance enforcement across applicable Azure assets; Defender's presence alone does not prove it.
- **Need:** In Azure, review Policy assignments/compliance, Defender recommendations, remediation tasks, exceptions, and resource coverage.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

**Excel-ready note**

> **<u>OPTIMAL</u>**
>
> NAC uses Azure PaaS with Defender configuration findings and cloud resource controls, where provider-managed resources replace conventional endpoint hosts. **Validation dependency:** Optimal is a provisional PaaS best-fit, contingent on continuous verified compliance enforcement across applicable Azure assets; Defender's presence alone does not prove it.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether verified device or virtual-asset compliance is used at access time and enforced during the full lifecycle.

**Documented foundation:** NAC is Azure PaaS; the checklist reports Defender findings and some unhealthy cloud configurations.

**Enterprise-aware interpretation:** The Optimal level is a **working best fit** in the system plus inherited enterprise environment. NAC uses Azure PaaS with Defender configuration findings and cloud resource controls, where provider-managed resources replace conventional endpoint hosts.

**Limit / why not treat the next level as verified:** Optimal is a provisional PaaS best-fit, contingent on continuous verified compliance enforcement across applicable Azure assets; Defender's presence alone does not prove it.

**Owner question:** In Azure, review Policy assignments/compliance, Defender recommendations, remediation tasks, exceptions, and resource coverage.

**Supporting source:** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS documents centrally updated antivirus, host baselines, Tanium, Tenable scanning, and CEC/DISC patch responsibilities.
- **Decision:** STARS has secure baselines, Tenable scanning, centrally updated antivirus and CEC/DISC patch operations. Enterprise coverage and automated remediation for all applicable Windows/Linux servers remain to be validated.
- **Need:** DISC/CEC should provide policy compliance reports, patch coverage and exceptions, and host enrollment lists.
- **Source (checklist quotation):** *VM/Server Hardening* : “virus definitions are automatically updated daily using a centrally managed update server.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS has secure baselines, Tenable scanning, centrally updated antivirus and CEC/DISC patch operations. **Validation dependency:** Enterprise coverage and automated remediation for all applicable Windows/Linux servers remain to be validated.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether verified device or virtual-asset compliance is used at access time and enforced during the full lifecycle.

**Documented foundation:** STARS documents centrally updated antivirus, host baselines, Tanium, Tenable scanning, and CEC/DISC patch responsibilities.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS has secure baselines, Tenable scanning, centrally updated antivirus and CEC/DISC patch operations.

**Limit / why not treat the next level as verified:** Enterprise coverage and automated remediation for all applicable Windows/Linux servers remain to be validated.

**Owner question:** DISC/CEC should provide policy compliance reports, patch coverage and exceptions, and host enrollment lists.

**Supporting source:** *VM/Server Hardening* : “virus definitions are automatically updated daily using a centrally managed update server.”

</details>

### Asset and Supply Chain Risk Management

**What this function asks:** whether physical and virtual asset inventory is joined to vendor, acquisition, baseline and third-party supply-chain risk assessment.

#### NAC | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** NAC inventory is documented in the Azure subscription, SSP, and CM Plan.
- **Decision:** NAC records cloud assets in its Azure subscription and documents them in its SSP/CM Plan, supported by security posture review. Full vendor, third-party, acquisition and software supply-chain risk automation is not evidenced.
- **Need:** Review component inventory/SBOM, procurement/vendor assessment, third-party service approvals and risk controls.
- **Source (checklist quotation):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> NAC records cloud assets in its Azure subscription and documents them in its SSP/CM Plan, supported by security posture review. **Validation dependency:** Full vendor, third-party, acquisition and software supply-chain risk automation is not evidenced.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether physical and virtual asset inventory is joined to vendor, acquisition, baseline and third-party supply-chain risk assessment.

**Documented foundation:** NAC inventory is documented in the Azure subscription, SSP, and CM Plan.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. NAC records cloud assets in its Azure subscription and documents them in its SSP/CM Plan, supported by security posture review.

**Limit / why not treat the next level as verified:** Full vendor, third-party, acquisition and software supply-chain risk automation is not evidenced.

**Owner question:** Review component inventory/SBOM, procurement/vendor assessment, third-party service approvals and risk controls.

**Supporting source:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS has hardware/software inventories, vulnerability scans, and vendor/end-of-life monitoring.
- **Decision:** STARS maintains host/software inventories, lifecycle/vulnerability processes and enterprise vendor/security notifications. Acquisition-wide vendor and component-risk assessment and automatic cross-vendor monitoring are unverified.
- **Need:** Ask enterprise SCRM/procurement owner for applicable vendor and acquisition evidence.
- **Source (checklist quotation):** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS maintains host/software inventories, lifecycle/vulnerability processes and enterprise vendor/security notifications. **Validation dependency:** Acquisition-wide vendor and component-risk assessment and automatic cross-vendor monitoring are unverified.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether physical and virtual asset inventory is joined to vendor, acquisition, baseline and third-party supply-chain risk assessment.

**Documented foundation:** STARS has hardware/software inventories, vulnerability scans, and vendor/end-of-life monitoring.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS maintains host/software inventories, lifecycle/vulnerability processes and enterprise vendor/security notifications.

**Limit / why not treat the next level as verified:** Acquisition-wide vendor and component-risk assessment and automatic cross-vendor monitoring are unverified.

**Owner question:** Ask enterprise SCRM/procurement owner for applicable vendor and acquisition evidence.

**Supporting source:** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

</details>

### Resource Access

**What this function asks:** whether devices report access-time attributes, those attributes are verified, and live device risk affects allow or deny.

#### NAC | <u>**OPTIMAL**</u>

- **Maturity level:** **Optimal**, preliminary best-fit.
- **Found:** NAC's Device Posture-Based Access entry says no client devices are deployed within the NAC environment.
- **Decision:** NAC's PaaS resources are governed by Azure resource-access mechanisms and enterprise identity, rather than user-managed host endpoints. High-priority provisional mapping only: Optimal specifically needs live device/virtual-asset risk used in resource access decisions; Azure hosting and SSO do not prove that condition.
- **Need:** ICAM/Entra: inspect NAC Conditional Access policy targeting, device filters/compliance grants, risk rules, and sign-in results.
- **Source (checklist quotation):** *Device Posture-Based Access* : “No client devices are deployed in the environment.”

**Excel-ready note**

> **<u>OPTIMAL</u>**
>
> NAC's PaaS resources are governed by Azure resource-access mechanisms and enterprise identity, rather than user-managed host endpoints. **Validation dependency:** High-priority provisional mapping only: Optimal specifically needs live device/virtual-asset risk used in resource access decisions; Azure hosting and SSO do not prove that condition.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether devices report access-time attributes, those attributes are verified, and live device risk affects allow or deny.

**Documented foundation:** NAC's Device Posture-Based Access entry says no client devices are deployed within the NAC environment.

**Enterprise-aware interpretation:** The Optimal level is a **working best fit** in the system plus inherited enterprise environment. NAC's PaaS resources are governed by Azure resource-access mechanisms and enterprise identity, rather than user-managed host endpoints.

**Limit / why not treat the next level as verified:** High-priority provisional mapping only: Optimal specifically needs live device/virtual-asset risk used in resource access decisions; Azure hosting and SSO do not prove that condition.

**Owner question:** ICAM/Entra: inspect NAC Conditional Access policy targeting, device filters/compliance grants, risk rules, and sign-in results.

**Supporting source:** *Device Posture-Based Access* : “No client devices are deployed in the environment.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** The STARS Device Posture-Based Access row is marked implemented/inherited by ICAM, but does not identify the device attribute checked.
- **Decision:** STARS lists device posture-based access as an inherited ICAM control and uses enterprise-managed access to hosted infrastructure. The exact verified device characteristics and applicability to STARS access are not stated; confirm with ICAM before finalizing.
- **Need:** ICAM/DISC: identify exact certificate, compliance, managed-device, or posture rule and its enforcement.
- **Source (checklist quotation):** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS lists device posture-based access as an inherited ICAM control and uses enterprise-managed access to hosted infrastructure. **Validation dependency:** The exact verified device characteristics and applicability to STARS access are not stated; confirm with ICAM before finalizing.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether devices report access-time attributes, those attributes are verified, and live device risk affects allow or deny.

**Documented foundation:** The STARS Device Posture-Based Access row is marked implemented/inherited by ICAM, but does not identify the device attribute checked.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS lists device posture-based access as an inherited ICAM control and uses enterprise-managed access to hosted infrastructure.

**Limit / why not treat the next level as verified:** The exact verified device characteristics and applicability to STARS access are not stated; confirm with ICAM before finalizing.

**Owner question:** ICAM/DISC: identify exact certificate, compliance, managed-device, or posture rule and its enforcement.

**Supporting source:** *Security Information Event Monitoring / Password Policy / Device Posture-Based Access* : “Inherited by ICAM.”

</details>

### Device Threat Protection

**What this function asks:** what endpoint/virtual-asset protection is deployed automatically, centrally enforced, monitored and used for automated response.

#### NAC | <u>**OPTIMAL**</u>

- **Maturity level:** **Optimal**, preliminary best-fit.
- **Found:** NAC's Endpoint Security/AV entry says it uses no traditional endpoints and Defender is enabled for applicable resources.
- **Decision:** NAC documents Defender enabled for its applicable PaaS resources; traditional host agents are not required on provider-managed PaaS. Provisional PaaS ceiling: verify protection plan coverage, central enforcement, automated threat-response and compliance monitoring against CISA Optimal language.
- **Need:** In Defender, confirm plans/coverage for each resource type, alerts, workflow automation, and required runtime protection.
- **Source (checklist quotation):** *Endpoint Security/AV* : “No endpoints that would require antivirus software exist on NAC. Defender is enabled for all devices and resource types.”

**Excel-ready note**

> **<u>OPTIMAL</u>**
>
> NAC documents Defender enabled for its applicable PaaS resources; traditional host agents are not required on provider-managed PaaS. **Validation dependency:** Provisional PaaS ceiling: verify protection plan coverage, central enforcement, automated threat-response and compliance monitoring against CISA Optimal language.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** what endpoint/virtual-asset protection is deployed automatically, centrally enforced, monitored and used for automated response.

**Documented foundation:** NAC's Endpoint Security/AV entry says it uses no traditional endpoints and Defender is enabled for applicable resources.

**Enterprise-aware interpretation:** The Optimal level is a **working best fit** in the system plus inherited enterprise environment. NAC documents Defender enabled for its applicable PaaS resources; traditional host agents are not required on provider-managed PaaS.

**Limit / why not treat the next level as verified:** Provisional PaaS ceiling: verify protection plan coverage, central enforcement, automated threat-response and compliance monitoring against CISA Optimal language.

**Owner question:** In Defender, confirm plans/coverage for each resource type, alerts, workflow automation, and required runtime protection.

**Supporting source:** *Endpoint Security/AV* : “No endpoints that would require antivirus software exist on NAC. Defender is enabled for all devices and resource types.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS describes centrally managed antivirus with automatically updated signatures and identifies Microsoft Defender AntiMalware, Tanium, and Tenable.
- **Decision:** STARS identifies Microsoft Defender AntiMalware, Tanium, centrally updated antivirus and Tenable vulnerability assessment. Full Linux/Windows enrollment and unified automated containment/response have not been demonstrated.
- **Need:** DISC: establish Windows/Linux asset coverage, agent status, central console integrations, response automation, and exclusions.
- **Source (checklist quotation):** *VM/Server Hardening* : “STARS Legacy employs Microsoft Defender AntiMalware.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS identifies Microsoft Defender AntiMalware, Tanium, centrally updated antivirus and Tenable vulnerability assessment. **Validation dependency:** Full Linux/Windows enrollment and unified automated containment/response have not been demonstrated.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** what endpoint/virtual-asset protection is deployed automatically, centrally enforced, monitored and used for automated response.

**Documented foundation:** STARS describes centrally managed antivirus with automatically updated signatures and identifies Microsoft Defender AntiMalware, Tanium, and Tenable.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS identifies Microsoft Defender AntiMalware, Tanium, centrally updated antivirus and Tenable vulnerability assessment.

**Limit / why not treat the next level as verified:** Full Linux/Windows enrollment and unified automated containment/response have not been demonstrated.

**Owner question:** DISC: establish Windows/Linux asset coverage, agent status, central console integrations, response automation, and exclusions.

**Supporting source:** *VM/Server Hardening* : “STARS Legacy employs Microsoft Defender AntiMalware.”

</details>

### Visibility and Analytics

**What this function asks:** whether automated asset inventory, endpoint monitoring and anomaly detection cover applicable devices and virtual assets.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** The NAC subscription inventories PaaS resources; Defender and Azure monitoring report configurations and vulnerabilities.
- **Decision:** NAC has Azure subscription inventory, Defender posture information and centrally forwarded platform/security telemetry. Verify completeness of virtual-asset monitoring and anomaly detection for all applicable services.
- **Need:** Check Azure Resource Graph/Defender inventory, discovered asset coverage, diagnostic streams and anomaly detections.
- **Source (checklist quotation):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC has Azure subscription inventory, Defender posture information and centrally forwarded platform/security telemetry.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether automated asset inventory, endpoint monitoring and anomaly detection cover applicable devices and virtual assets.

**Documented foundation:** The NAC subscription inventories PaaS resources; Defender and Azure monitoring report configurations and vulnerabilities.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC has Azure subscription inventory, Defender posture information and centrally forwarded platform/security telemetry.

**Limit / why not treat the next level as verified:** Verify completeness of virtual-asset monitoring and anomaly detection for all applicable services.

**Owner question:** Check Azure Resource Graph/Defender inventory, discovered asset coverage, diagnostic streams and anomaly detections.

**Supporting source:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS identifies hardware/software inventory, Tenable continuous vulnerability monitoring, Tanium, and system logs.
- **Decision:** STARS uses documented inventories, Tenable, Tanium and enterprise host/security monitoring to establish device visibility. DISC needs to confirm all-server tool coverage and automated endpoint anomaly analytics.
- **Need:** DISC: verify enrolled host list, scan frequency, endpoint detections, and ownership of provider-only telemetry.
- **Source (checklist quotation):** *VM/Server Hardening* : “We have Tanium in place”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS uses documented inventories, Tenable, Tanium and enterprise host/security monitoring to establish device visibility.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether automated asset inventory, endpoint monitoring and anomaly detection cover applicable devices and virtual assets.

**Documented foundation:** STARS identifies hardware/software inventory, Tenable continuous vulnerability monitoring, Tanium, and system logs.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS uses documented inventories, Tenable, Tanium and enterprise host/security monitoring to establish device visibility.

**Limit / why not treat the next level as verified:** DISC needs to confirm all-server tool coverage and automated endpoint anomaly analytics.

**Owner question:** DISC: verify enrolled host list, scan frequency, endpoint detections, and ownership of provider-only telemetry.

**Supporting source:** *VM/Server Hardening* : “We have Tanium in place”

</details>

### Automation and Orchestration

**What this function asks:** whether tools automatically register, provision, configure, isolate, remediate and deprovision assets.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC uses PaaS; meeting notes mention infrastructure-as-code and platform-managed workflows.
- **Decision:** NAC inherits PaaS provisioning/configuration and the meeting describes infrastructure-as-code workflows for the cloud resources. IaC scope and response automation need validation; automated isolation and remediation are not established by the checklist alone.
- **Need:** Azure/platform owner: show provisioning pipeline, policy automation, alerts-to-remediation, and deletion workflow.
- **Source (checklist quotation):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC inherits PaaS provisioning/configuration and the meeting describes infrastructure-as-code workflows for the cloud resources. **Validation dependency:** IaC scope and response automation need validation; automated isolation and remediation are not established by the checklist alone.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether tools automatically register, provision, configure, isolate, remediate and deprovision assets.

**Documented foundation:** NAC uses PaaS; meeting notes mention infrastructure-as-code and platform-managed workflows.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC inherits PaaS provisioning/configuration and the meeting describes infrastructure-as-code workflows for the cloud resources.

**Limit / why not treat the next level as verified:** IaC scope and response automation need validation; automated isolation and remediation are not established by the checklist alone.

**Owner question:** Azure/platform owner: show provisioning pipeline, policy automation, alerts-to-remediation, and deletion workflow.

**Supporting source:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS documents automated AV-signature updates and enterprise-managed patching/scanning.
- **Decision:** STARS receives centralized scanning, signature updates and patch-related operations through enterprise/DISC/CEC services. Automated identification/isolation/remediation of noncompliant assets is an unresolved provider question.
- **Need:** DISC/CEC: demonstrate one noncompliant-host lifecycle, including discovery, isolation, remediation and return to service.
- **Source (checklist quotation):** *PKI Management / VM/Server Hardening* : “For the most part, OS patches/etc. are handled via satellite server managed by CEC/DISC.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS receives centralized scanning, signature updates and patch-related operations through enterprise/DISC/CEC services. **Validation dependency:** Automated identification/isolation/remediation of noncompliant assets is an unresolved provider question.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether tools automatically register, provision, configure, isolate, remediate and deprovision assets.

**Documented foundation:** STARS documents automated AV-signature updates and enterprise-managed patching/scanning.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS receives centralized scanning, signature updates and patch-related operations through enterprise/DISC/CEC services.

**Limit / why not treat the next level as verified:** Automated identification/isolation/remediation of noncompliant assets is an unresolved provider question.

**Owner question:** DISC/CEC: demonstrate one noncompliant-host lifecycle, including discovery, isolation, remediation and return to service.

**Supporting source:** *PKI Management / VM/Server Hardening* : “For the most part, OS patches/etc. are handled via satellite server managed by CEC/DISC.”

</details>

### Governance

**What this function asks:** whether policies govern assets across acquisition through retirement, and how automated their enforcement is.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC cites SSP/CM Plan, cloud security requirements, Azure Defender security posture, and configuration review.
- **Decision:** NAC uses the Azure subscription inventory, Defender configuration findings, SSP/CM documentation and cloud security policy processes. Automated policy enforcement across every lifecycle stage and self-remediation are not confirmed.
- **Need:** Review policy-assignment scope, approved exceptions, asset ownership, and enforcement audit trail.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses the Azure subscription inventory, Defender configuration findings, SSP/CM documentation and cloud security policy processes.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether policies govern assets across acquisition through retirement, and how automated their enforcement is.

**Documented foundation:** NAC cites SSP/CM Plan, cloud security requirements, Azure Defender security posture, and configuration review.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses the Azure subscription inventory, Defender configuration findings, SSP/CM documentation and cloud security policy processes.

**Limit / why not treat the next level as verified:** Automated policy enforcement across every lifecycle stage and self-remediation are not confirmed.

**Owner question:** Review policy-assignment scope, approved exceptions, asset ownership, and enforcement audit trail.

**Supporting source:** *Cloud Platform Hardening* : “Azure Defender shows unhealthy configuration settings.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS has SSP/CMP, asset listings, baseline requirements, GFE controls, change control and enterprise hosting responsibilities.
- **Decision:** STARS has documented enterprise hosting standards, host baselines, change control, software inventories and vulnerability governance. Some provider-managed and manual tasks remain; comprehensive automated lifecycle policy enforcement is unverified.
- **Need:** DISC/CEC: supply baseline compliance reports, enterprise control scope and policy enforcement mechanisms.
- **Source (checklist quotation):** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS has documented enterprise hosting standards, host baselines, change control, software inventories and vulnerability governance.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether policies govern assets across acquisition through retirement, and how automated their enforcement is.

**Documented foundation:** STARS has SSP/CMP, asset listings, baseline requirements, GFE controls, change control and enterprise hosting responsibilities.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS has documented enterprise hosting standards, host baselines, change control, software inventories and vulnerability governance.

**Limit / why not treat the next level as verified:** Some provider-managed and manual tasks remain; comprehensive automated lifecycle policy enforcement is unverified.

**Owner question:** DISC/CEC: supply baseline compliance reports, enterprise control scope and policy enforcement mechanisms.

**Supporting source:** *Complete Inventory* : “Virtual Machines are detailed in the CP (Section 2.1 'System Overview'), and SSP (Section 9 'General System Description/Purpose').”

</details>

## Networks

### Network Segmentation

**What this function asks:** which workloads have isolated service-specific ingress and egress versus broad perimeter segments, and whether connections are JIT.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC describes VNets and private connectivity between APIM and storage, with WAF/App Gateway for applicable entry points. The checklist's Network Segmentation row is marked Planned.
- **Decision:** NAC uses Azure networking, private connectivity, application gateways and protective boundaries to isolate applicable application components. Check the 'Planned' checklist status and whether most resource paths have service-specific controls; dynamic JIT microsegmentation is unconfirmed.
- **Need:** Azure: validate current subnet, NSG, route, private endpoint, APIM and WAF associations and exact production scope.
- **Source (checklist quotation):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses Azure networking, private connectivity, application gateways and protective boundaries to isolate applicable application components.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** which workloads have isolated service-specific ingress and egress versus broad perimeter segments, and whether connections are JIT.

**Documented foundation:** NAC describes VNets and private connectivity between APIM and storage, with WAF/App Gateway for applicable entry points. The checklist's Network Segmentation row is marked Planned.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses Azure networking, private connectivity, application gateways and protective boundaries to isolate applicable application components.

**Limit / why not treat the next level as verified:** Check the 'Planned' checklist status and whether most resource paths have service-specific controls; dynamic JIT microsegmentation is unconfirmed.

**Owner question:** Azure: validate current subnet, NSG, route, private endpoint, APIM and WAF associations and exact production scope.

**Supporting source:** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS describes a three-tier architecture, DMZ for OSA/ORA, enterprise firewalls and separated internal boundaries.
- **Decision:** STARS uses a three-tier web/app/database architecture, OSA/ORA DMZ, enterprise firewalls and defined internal network boundaries. System-wide micro-perimeters and dynamic just-in-time interconnections are not documented.
- **Need:** DISC network owner: review current rule sets, segment mappings and any micro-segmentation.
- **Source (checklist quotation):** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS uses a three-tier web/app/database architecture, OSA/ORA DMZ, enterprise firewalls and defined internal network boundaries.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** which workloads have isolated service-specific ingress and egress versus broad perimeter segments, and whether connections are JIT.

**Documented foundation:** STARS describes a three-tier architecture, DMZ for OSA/ORA, enterprise firewalls and separated internal boundaries.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS uses a three-tier web/app/database architecture, OSA/ORA DMZ, enterprise firewalls and defined internal network boundaries.

**Limit / why not treat the next level as verified:** System-wide micro-perimeters and dynamic just-in-time interconnections are not documented.

**Owner question:** DISC network owner: review current rule sets, segment mappings and any micro-segmentation.

**Supporting source:** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

</details>

### Network Traffic Management

**What this function asks:** whether application traffic profiles and rules are reviewed manually, adjusted dynamically, and prioritized by risk.

#### NAC | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** NAC identifies Azure routing, NSGs and APIM/App Gateway traffic controls.
- **Decision:** NAC routes applicable application traffic through defined Azure paths, NSGs, gateway and APIM-related controls. Risk-aware dynamic adjustment of application traffic profiles is not demonstrated.
- **Need:** Azure/network owner: show application traffic profiles, reviews and rule-change automation.
- **Source (checklist quotation):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> NAC routes applicable application traffic through defined Azure paths, NSGs, gateway and APIM-related controls.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether application traffic profiles and rules are reviewed manually, adjusted dynamically, and prioritized by risk.

**Documented foundation:** NAC identifies Azure routing, NSGs and APIM/App Gateway traffic controls.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. NAC routes applicable application traffic through defined Azure paths, NSGs, gateway and APIM-related controls.

**Limit / why not treat the next level as verified:** Risk-aware dynamic adjustment of application traffic profiles is not demonstrated.

**Owner question:** Azure/network owner: show application traffic profiles, reviews and rule-change automation.

**Supporting source:** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS documents static firewalls, ports/protocols, IDS/IPS, URL filtering, and DMZ traffic controls.
- **Decision:** STARS uses enterprise firewalls, IDS/IPS, protocols, DMZ boundaries and defined connectivity rules. Dynamic application profile review or risk-responsive network rule adjustment is unverified.
- **Need:** DISC network owner: supply network flow profiles, review cadence and change mechanism.
- **Source (checklist quotation):** *Network Segmentation* : “AJP over 8009”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS uses enterprise firewalls, IDS/IPS, protocols, DMZ boundaries and defined connectivity rules.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether application traffic profiles and rules are reviewed manually, adjusted dynamically, and prioritized by risk.

**Documented foundation:** STARS documents static firewalls, ports/protocols, IDS/IPS, URL filtering, and DMZ traffic controls.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS uses enterprise firewalls, IDS/IPS, protocols, DMZ boundaries and defined connectivity rules.

**Limit / why not treat the next level as verified:** Dynamic application profile review or risk-responsive network rule adjustment is unverified.

**Owner question:** DISC network owner: supply network flow profiles, review cadence and change mechanism.

**Supporting source:** *Network Segmentation* : “AJP over 8009”

</details>

### Traffic Encryption

**What this function asks:** how much internal and external traffic is encrypted and whether keys/certificates rotate and algorithms adapt.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC's Encryption in Transit row is Fully Implemented and says function/web apps are configured for HTTPS and TLS 1.2.
- **Decision:** NAC describes HTTPS/TLS 1.2 for web and function apps with Azure cryptographic and key-management capabilities. Extent of encryption for every internal path and automatic rotation/cryptographic agility requires verification.
- **Need:** Azure: inspect minimum TLS, HTTPS-only settings, internal service-to-service links and certificate rotation.
- **Source (checklist quotation):** *Encryption in Transit* : “all function apps and web applications are configured for both HTTPS using TLS 1.2”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC describes HTTPS/TLS 1.2 for web and function apps with Azure cryptographic and key-management capabilities.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** how much internal and external traffic is encrypted and whether keys/certificates rotate and algorithms adapt.

**Documented foundation:** NAC's Encryption in Transit row is Fully Implemented and says function/web apps are configured for HTTPS and TLS 1.2.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC describes HTTPS/TLS 1.2 for web and function apps with Azure cryptographic and key-management capabilities.

**Limit / why not treat the next level as verified:** Extent of encryption for every internal path and automatic rotation/cryptographic agility requires verification.

**Owner question:** Azure: inspect minimum TLS, HTTPS-only settings, internal service-to-service links and certificate rotation.

**Supporting source:** *Encryption in Transit* : “all function apps and web applications are configured for both HTTPS using TLS 1.2”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS documents HTTPS/TLS, SQL connection encryption, IPsec and PKI; its Encryption in Transit row is Partially Implemented and notes AJP/8009.
- **Decision:** STARS documents TLS/HTTPS, SQL connection encryption and PKI/IPsec but has an explicit 'Partially Implemented' transit-encryption status. AJP/8009 and other internal connections must be reconciled before supporting Advanced.
- **Need:** DISC/application owner: enumerate every connection, including AJP, and provide transport-encryption configuration.
- **Source (checklist quotation):** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS documents TLS/HTTPS, SQL connection encryption and PKI/IPsec but has an explicit 'Partially Implemented' transit-encryption status.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** how much internal and external traffic is encrypted and whether keys/certificates rotate and algorithms adapt.

**Documented foundation:** STARS documents HTTPS/TLS, SQL connection encryption, IPsec and PKI; its Encryption in Transit row is Partially Implemented and notes AJP/8009.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS documents TLS/HTTPS, SQL connection encryption and PKI/IPsec but has an explicit 'Partially Implemented' transit-encryption status.

**Limit / why not treat the next level as verified:** AJP/8009 and other internal connections must be reconciled before supporting Advanced.

**Owner question:** DISC/application owner: enumerate every connection, including AJP, and provide transport-encryption configuration.

**Supporting source:** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

</details>

### Network Resilience

**What this function asks:** whether network services are redundant, dynamically available and adapted to mission needs.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC is hosted on Azure PaaS, which offers resilience options.
- **Decision:** NAC operates on Azure PaaS, inheriting managed availability and resilience options appropriate to its resource types. Actual configured redundancy, zones, recovery objectives and failover behavior require Azure validation.
- **Need:** Azure: check service SKU/zone configuration, failover, outage tests and RTO/RPO.
- **Source (checklist quotation):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC operates on Azure PaaS, inheriting managed availability and resilience options appropriate to its resource types. **Validation dependency:** Actual configured redundancy, zones, recovery objectives and failover behavior require Azure validation.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether network services are redundant, dynamically available and adapted to mission needs.

**Documented foundation:** NAC is hosted on Azure PaaS, which offers resilience options.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC operates on Azure PaaS, inheriting managed availability and resilience options appropriate to its resource types.

**Limit / why not treat the next level as verified:** Actual configured redundancy, zones, recovery objectives and failover behavior require Azure validation.

**Owner question:** Azure: check service SKU/zone configuration, failover, outage tests and RTO/RPO.

**Supporting source:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS describes clustered web/application servers, a DISC DR site and contingency/backups.
- **Decision:** STARS describes clustered web/application servers, DISC hosting and disaster-recovery infrastructure. Extent of dynamic network resilience across all mission-critical applications requires DISC confirmation.
- **Need:** DISC/DR owner: show failover design/test outcomes, service scope and recovery objectives.
- **Source (checklist quotation):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS describes clustered web/application servers, DISC hosting and disaster-recovery infrastructure. **Validation dependency:** Extent of dynamic network resilience across all mission-critical applications requires DISC confirmation.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether network services are redundant, dynamically available and adapted to mission needs.

**Documented foundation:** STARS describes clustered web/application servers, a DISC DR site and contingency/backups.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS describes clustered web/application servers, DISC hosting and disaster-recovery infrastructure.

**Limit / why not treat the next level as verified:** Extent of dynamic network resilience across all mission-critical applications requires DISC confirmation.

**Owner question:** DISC/DR owner: show failover design/test outcomes, service scope and recovery objectives.

**Supporting source:** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

</details>

### Visibility and Analytics

**What this function asks:** whether network telemetry creates detections, correlations, and cross-environment awareness.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC forwards cloud/application logs to Splunk and has Defender monitoring and firewall telemetry where enabled.
- **Decision:** NAC has Azure/Defender telemetry, security logging, gateway-related visibility and real-time Splunk analysis. Network-specific detections, source completeness and cross-environment correlation require verification.
- **Need:** Azure/SOC: enumerate network/flow/WAF/IDS telemetry, analytic rules, triage and hunting coverage.
- **Source (checklist quotation):** *Security Information Event Monitoring* : “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC has Azure/Defender telemetry, security logging, gateway-related visibility and real-time Splunk analysis.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether network telemetry creates detections, correlations, and cross-environment awareness.

**Documented foundation:** NAC forwards cloud/application logs to Splunk and has Defender monitoring and firewall telemetry where enabled.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC has Azure/Defender telemetry, security logging, gateway-related visibility and real-time Splunk analysis.

**Limit / why not treat the next level as verified:** Network-specific detections, source completeness and cross-environment correlation require verification.

**Owner question:** Azure/SOC: enumerate network/flow/WAF/IDS telemetry, analytic rules, triage and hunting coverage.

**Supporting source:** *Security Information Event Monitoring* : “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS describes enterprise firewall/IDS monitoring, security-event forwarding and recurring review.
- **Decision:** STARS benefits from enterprise firewalls/IDS, infrastructure monitoring, Splunk and recurring audit/security monitoring. DISC/SOC must confirm source coverage and automated cross-source network analytics.
- **Need:** DISC/SOC: identify forwarded IDS/firewall sources, alerts, and correlation detections.
- **Source (checklist quotation):** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS benefits from enterprise firewalls/IDS, infrastructure monitoring, Splunk and recurring audit/security monitoring.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether network telemetry creates detections, correlations, and cross-environment awareness.

**Documented foundation:** STARS describes enterprise firewall/IDS monitoring, security-event forwarding and recurring review.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS benefits from enterprise firewalls/IDS, infrastructure monitoring, Splunk and recurring audit/security monitoring.

**Limit / why not treat the next level as verified:** DISC/SOC must confirm source coverage and automated cross-source network analytics.

**Owner question:** DISC/SOC: identify forwarded IDS/firewall sources, alerts, and correlation detections.

**Supporting source:** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

</details>

### Automation and Orchestration

**What this function asks:** whether network resources, policies and configuration are managed by automated change tools or IaC.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** The meeting mentions NAC IaC, but the NAC checklist does not document a specific automated network configuration lifecycle.
- **Decision:** NAC's Azure PaaS platform and meeting-identified infrastructure-as-code practices support automated cloud/network configuration. Actual network IaC coverage, approval/expiry automation and policy integration are not documented in the checklist.
- **Need:** Azure/DevOps: inspect infrastructure repositories, deployment runs, approvals and automated rule expiry.
- **Source (checklist quotation):** *Network Architecture* : “Architecture Diagrams - Network, Cloud, Security, etc.” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC's Azure PaaS platform and meeting-identified infrastructure-as-code practices support automated cloud/network configuration. **Validation dependency:** Actual network IaC coverage, approval/expiry automation and policy integration are not documented in the checklist.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether network resources, policies and configuration are managed by automated change tools or IaC.

**Documented foundation:** The meeting mentions NAC IaC, but the NAC checklist does not document a specific automated network configuration lifecycle.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC's Azure PaaS platform and meeting-identified infrastructure-as-code practices support automated cloud/network configuration.

**Limit / why not treat the next level as verified:** Actual network IaC coverage, approval/expiry automation and policy integration are not documented in the checklist.

**Owner question:** Azure/DevOps: inspect infrastructure repositories, deployment runs, approvals and automated rule expiry.

**Source caveat:** The quoted row states the requirement, not implementation. **Supporting source:** *Network Architecture* : “Architecture Diagrams - Network, Cloud, Security, etc.” (**requirement, not implementation; not evidence that it was implemented**).

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS network services are operated through DISC/CEC enterprise infrastructure.
- **Decision:** STARS network services are managed through DISC/CEC enterprise infrastructure rather than only STARS application personnel. Provider-specific automated network changes and configuration lifecycle need DISC verification.
- **Need:** DISC network engineering: provide automation tooling and sample policy change records.
- **Source (checklist quotation):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS network services are managed through DISC/CEC enterprise infrastructure rather than only STARS application personnel. **Validation dependency:** Provider-specific automated network changes and configuration lifecycle need DISC verification.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether network resources, policies and configuration are managed by automated change tools or IaC.

**Documented foundation:** STARS network services are operated through DISC/CEC enterprise infrastructure.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS network services are managed through DISC/CEC enterprise infrastructure rather than only STARS application personnel.

**Limit / why not treat the next level as verified:** Provider-specific automated network changes and configuration lifecycle need DISC verification.

**Owner question:** DISC network engineering: provide automation tooling and sample policy change records.

**Supporting source:** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

</details>

### Governance

**What this function asks:** whether common enterprise network policy is tailored, automated, periodically updated and context-sensitive.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC has documented network architecture and cloud-security expectations with application-specific firewall and private-link configuration.
- **Decision:** NAC combines enterprise network/security requirements with application-specific Azure routing, private access and gateway protections. Confirm centralized policy automation and how security-rule reviews and exceptions are handled.
- **Need:** Network/Azure governance owner: confirm policy scope, exception tracking and rule recertification.
- **Source (checklist quotation):** *Firewall/IDS/IPS / Web Application Firewall* : “WAF is in place and configured EXCEPT for APIM.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC combines enterprise network/security requirements with application-specific Azure routing, private access and gateway protections.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether common enterprise network policy is tailored, automated, periodically updated and context-sensitive.

**Documented foundation:** NAC has documented network architecture and cloud-security expectations with application-specific firewall and private-link configuration.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC combines enterprise network/security requirements with application-specific Azure routing, private access and gateway protections.

**Limit / why not treat the next level as verified:** Confirm centralized policy automation and how security-rule reviews and exceptions are handled.

**Owner question:** Network/Azure governance owner: confirm policy scope, exception tracking and rule recertification.

**Supporting source:** *Firewall/IDS/IPS / Web Application Firewall* : “WAF is in place and configured EXCEPT for APIM.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS combines USDA/DISC network governance with system-specific DMZ, firewall and change-control requirements.
- **Decision:** STARS network controls operate under USDA/DISC rules with application-specific segmentation, firewall requirements and change control. Adaptive automated enforcement and provider responsibility boundaries remain to be documented.
- **Need:** DISC: show governance policy mapping and automation for network security changes.
- **Source (checklist quotation):** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS network controls operate under USDA/DISC rules with application-specific segmentation, firewall requirements and change control.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether common enterprise network policy is tailored, automated, periodically updated and context-sensitive.

**Documented foundation:** STARS combines USDA/DISC network governance with system-specific DMZ, firewall and change-control requirements.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS network controls operate under USDA/DISC rules with application-specific segmentation, firewall requirements and change control.

**Limit / why not treat the next level as verified:** Adaptive automated enforcement and provider responsibility boundaries remain to be documented.

**Owner question:** DISC: show governance policy mapping and automation for network security changes.

**Supporting source:** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

</details>

## Applications and Workloads

### Application Access

**What this function asks:** whether app authorization uses identity, device, resource and time context rather than only static RBAC.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC authenticates via Azure/enterprise SSO and uses authorization controls described as least privilege.
- **Decision:** NAC uses enterprise SSO and application access controls, reducing reliance on local static authentication. Continuous behavioral authorization and device/context-based authorization for every relevant action are not established.
- **Need:** App/ICAM: inspect authorization rules, access tokens/expiry, step-up conditions and entitlement review.
- **Source (checklist quotation):** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses enterprise SSO and application access controls, reducing reliance on local static authentication.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether app authorization uses identity, device, resource and time context rather than only static RBAC.

**Documented foundation:** NAC authenticates via Azure/enterprise SSO and uses authorization controls described as least privilege.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses enterprise SSO and application access controls, reducing reliance on local static authentication.

**Limit / why not treat the next level as verified:** Continuous behavioral authorization and device/context-based authorization for every relevant action are not established.

**Owner question:** App/ICAM: inspect authorization rules, access tokens/expiry, step-up conditions and entitlement review.

**Supporting source:** *SSO for Cloud Access / Least Privilege for IAM* : “Fully inherited from Azure AAD as well as CEC/eAuth. All access to Azure NAC environment is through SSO using PIV cards.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS uses eAuthentication/EAD with application RBAC and privileges stored in FNS Common DB.
- **Decision:** STARS uses EAD/eAuthentication/PIV and defined STARS roles that control application functions. Per-request contextual authorization, risk-based updates and time-bound privileges require confirmation.
- **Need:** App/ICAM: show effective access decisions, time/context factors and privileged-role reviews.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS uses EAD/eAuthentication/PIV and defined STARS roles that control application functions.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether app authorization uses identity, device, resource and time context rather than only static RBAC.

**Documented foundation:** STARS uses eAuthentication/EAD with application RBAC and privileges stored in FNS Common DB.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS uses EAD/eAuthentication/PIV and defined STARS roles that control application functions.

**Limit / why not treat the next level as verified:** Per-request contextual authorization, risk-based updates and time-bound privileges require confirmation.

**Owner question:** App/ICAM: show effective access decisions, time/context factors and privileged-role reviews.

**Supporting source:** *Cloud Platform Hardening* : “STARS system user permissions are stored within the FNS Common DB and managed by functionality in the STARS application itself.”

</details>

### Application Threat Protections

**What this function asks:** whether protections guard specific application workflows and threats, not simply generic perimeter traffic.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC has WAF/App Gateway/Front Door controls for applicable apps plus Defender, Invicti and SonarQube. The checklist notes APIM coverage exceptions or pending mitigations.
- **Decision:** NAC uses Defender, Azure gateway/WAF controls and SAST/DAST tooling, providing layered cloud/application protection. Checklist WAF/APIM exceptions and dynamic workflow-specific defenses should be verified; testing is not a substitute for runtime protection.
- **Need:** Azure/AppSec: confirm per-endpoint WAF coverage, enforced rules, TLS-inspection boundaries and protection for APIM.
- **Source (checklist quotation):** *Firewall/IDS/IPS / Web Application Firewall* : “WAF is in place and configured EXCEPT for APIM.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses Defender, Azure gateway/WAF controls and SAST/DAST tooling, providing layered cloud/application protection. **Validation dependency:** Checklist WAF/APIM exceptions and dynamic workflow-specific defenses should be verified; testing is not a substitute for runtime protection.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether protections guard specific application workflows and threats, not simply generic perimeter traffic.

**Documented foundation:** NAC has WAF/App Gateway/Front Door controls for applicable apps plus Defender, Invicti and SonarQube. The checklist notes APIM coverage exceptions or pending mitigations.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses Defender, Azure gateway/WAF controls and SAST/DAST tooling, providing layered cloud/application protection.

**Limit / why not treat the next level as verified:** Checklist WAF/APIM exceptions and dynamic workflow-specific defenses should be verified; testing is not a substitute for runtime protection.

**Owner question:** Azure/AppSec: confirm per-endpoint WAF coverage, enforced rules, TLS-inspection boundaries and protection for APIM.

**Supporting source:** *Firewall/IDS/IPS / Web Application Firewall* : “WAF is in place and configured EXCEPT for APIM.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS lists IDS/IPS, enterprise firewalls, SonarQube, Invicti, Tenable and a WAF requirement with unclear actual coverage.
- **Decision:** STARS identifies enterprise firewall/IDS, SonarQube, Invicti and Tenable as layers of application and infrastructure security. Which externally facing endpoints are actually behind WAF, and whether advanced protections reach all workflows, is unresolved.
- **Need:** DISC/AppSec: distinguish WAF from network firewall, validate OSA/ORA coverage and runtime protections.
- **Source (checklist quotation):** *Host Audit Logging / Web Application Scanning* : “STARS is being scanned through Invicti.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS identifies enterprise firewall/IDS, SonarQube, Invicti and Tenable as layers of application and infrastructure security. **Validation dependency:** Which externally facing endpoints are actually behind WAF, and whether advanced protections reach all workflows, is unresolved.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether protections guard specific application workflows and threats, not simply generic perimeter traffic.

**Documented foundation:** STARS lists IDS/IPS, enterprise firewalls, SonarQube, Invicti, Tenable and a WAF requirement with unclear actual coverage.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS identifies enterprise firewall/IDS, SonarQube, Invicti and Tenable as layers of application and infrastructure security.

**Limit / why not treat the next level as verified:** Which externally facing endpoints are actually behind WAF, and whether advanced protections reach all workflows, is unresolved.

**Owner question:** DISC/AppSec: distinguish WAF from network firewall, validate OSA/ORA coverage and runtime protections.

**Supporting source:** *Host Audit Logging / Web Application Scanning* : “STARS is being scanned through Invicti.”

</details>

### Accessible Applications

**What this function asks:** how many applicable mission-critical applications authorized users can access securely without broad network exposure.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC documentation describes protected Azure endpoints, VNet/private links and application gateway/APIM paths.
- **Decision:** NAC uses controlled Azure application ingress and private resource connectivity for authorized application access. Applicability and coverage of all critical user-facing functions require confirmation.
- **Need:** Application owner: map each critical NAC application and its authorized access path.
- **Source (checklist quotation):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses controlled Azure application ingress and private resource connectivity for authorized application access.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** how many applicable mission-critical applications authorized users can access securely without broad network exposure.

**Documented foundation:** NAC documentation describes protected Azure endpoints, VNet/private links and application gateway/APIM paths.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses controlled Azure application ingress and private resource connectivity for authorized application access.

**Limit / why not treat the next level as verified:** Applicability and coverage of all critical user-facing functions require confirmation.

**Owner question:** Application owner: map each critical NAC application and its authorized access path.

**Supporting source:** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS describes external OSA/ORA components available through DMZ-protected paths and internal restricted applications.
- **Decision:** STARS exposes necessary OSA/ORA services via DMZ while keeping internal tiers protected through enterprise network controls. Confirm that all relevant mission-critical application functions have appropriately controlled authorized access.
- **Need:** App/DISC: identify all mission-critical STARS apps and whether authorized users can reach each via public/private paths.
- **Source (checklist quotation):** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS exposes necessary OSA/ORA services via DMZ while keeping internal tiers protected through enterprise network controls.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** how many applicable mission-critical applications authorized users can access securely without broad network exposure.

**Documented foundation:** STARS describes external OSA/ORA components available through DMZ-protected paths and internal restricted applications.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS exposes necessary OSA/ORA services via DMZ while keeping internal tiers protected through enterprise network controls.

**Limit / why not treat the next level as verified:** Confirm that all relevant mission-critical application functions have appropriately controlled authorized access.

**Owner question:** App/DISC: identify all mission-critical STARS apps and whether authorized users can reach each via public/private paths.

**Supporting source:** *Firewall/IDS/IPS* : “The Online Store Application (OSA) and Online Re-authorization Application (ORA) are part of LEGACY STARS but sit within their own Demilitarized Zone (DMZ).”

</details>

### Secure Application Development and Deployment Workflow

**What this function asks:** how development, testing, deployment, approvals and production access are automated and separated.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC says security testing is CI/CD-integrated and describes separate development, test and preproduction environments.
- **Decision:** NAC documents SAST/DAST integration with CI/CD and separate development, testing and production environments. Coordinated release roles, production administrative access and immutable deployment features are not fully evidenced.
- **Need:** DevOps: provide pipeline definition, environment gates, approval records and production access restrictions.
- **Source (checklist quotation):** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC documents SAST/DAST integration with CI/CD and separate development, testing and production environments.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** how development, testing, deployment, approvals and production access are automated and separated.

**Documented foundation:** NAC says security testing is CI/CD-integrated and describes separate development, test and preproduction environments.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC documents SAST/DAST integration with CI/CD and separate development, testing and production environments.

**Limit / why not treat the next level as verified:** Coordinated release roles, production administrative access and immutable deployment features are not fully evidenced.

**Owner question:** DevOps: provide pipeline definition, environment gates, approval records and production access restrictions.

**Supporting source:** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS describes Agile SDLC, Jira, Remedy, TFS, QA, UAT and staging, plus formal change control.
- **Decision:** STARS has an Agile SDLC, QA/UAT/staging environments and formal change-management tools/processes. Fully automated CI/CD deployment and production access separation across Legacy STARS and 3.0 are unverified.
- **Need:** STARS development team: supply current pipeline and release records for Legacy versus 3.0.
- **Source (checklist quotation):** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS has an Agile SDLC, QA/UAT/staging environments and formal change-management tools/processes.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** how development, testing, deployment, approvals and production access are automated and separated.

**Documented foundation:** STARS describes Agile SDLC, Jira, Remedy, TFS, QA, UAT and staging, plus formal change control.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS has an Agile SDLC, QA/UAT/staging environments and formal change-management tools/processes.

**Limit / why not treat the next level as verified:** Fully automated CI/CD deployment and production access separation across Legacy STARS and 3.0 are unverified.

**Owner question:** STARS development team: supply current pipeline and release records for Legacy versus 3.0.

**Source caveat:** The quoted row states the requirement, not implementation. **Supporting source:** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

</details>

### Application Security Testing

**What this function asks:** whether SAST/DAST and other security tests occur during the development lifecycle, gate releases and cover deployed workloads.

#### NAC | <u>**OPTIMAL**</u>

- **Maturity level:** **Optimal**, preliminary best-fit.
- **Found:** NAC explicitly states that SonarQube scans code every commit, Invicti runs scheduled DAST, and SAST/DAST are integrated with CI/CD.
- **Decision:** NAC explicitly reports CI/CD-integrated automated SAST/DAST, SonarQube analysis on each commit and recurring Invicti assessments. Provisional Optimal based on reported lifecycle automation; confirm current pipeline runs, scan target coverage and enterprise applicability.
- **Need:** AppSec/DevOps: verify scan executions, target environments and release gates; do not equate checklist Fully Implemented with enterprise-wide Optimal.
- **Source (checklist quotation):** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Excel-ready note**

> **<u>OPTIMAL</u>**
>
> NAC explicitly reports CI/CD-integrated automated SAST/DAST, SonarQube analysis on each commit and recurring Invicti assessments. **Validation dependency:** Provisional Optimal based on reported lifecycle automation; confirm current pipeline runs, scan target coverage and enterprise applicability.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether SAST/DAST and other security tests occur during the development lifecycle, gate releases and cover deployed workloads.

**Documented foundation:** NAC explicitly states that SonarQube scans code every commit, Invicti runs scheduled DAST, and SAST/DAST are integrated with CI/CD.

**Enterprise-aware interpretation:** The Optimal level is a **working best fit** in the system plus inherited enterprise environment. NAC explicitly reports CI/CD-integrated automated SAST/DAST, SonarQube analysis on each commit and recurring Invicti assessments.

**Limit / why not treat the next level as verified:** Provisional Optimal based on reported lifecycle automation; confirm current pipeline runs, scan target coverage and enterprise applicability.

**Owner question:** AppSec/DevOps: verify scan executions, target environments and release gates; do not equate checklist Fully Implemented with enterprise-wide Optimal.

**Supporting source:** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS notes indicate SonarQube, Invicti and Tenable use, but older narrative says Legacy STARS lacked defined pre-release SAST procedures and CI/CD integration.
- **Decision:** STARS uses SonarQube, Invicti and Tenable, with security assessment incorporated into its operating process. Legacy STARS pre-release testing and uniform CI/CD integration are contradictory/unconfirmed, so Optimal is not supported.
- **Need:** AppSec: reconcile legacy/current practices, scan schedules, and whether builds/releases are gated.
- **Source (checklist quotation):** *Static Application Security Testing / Database Audit Logging* : “STARS is being scanned through SonarQube.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS uses SonarQube, Invicti and Tenable, with security assessment incorporated into its operating process.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether SAST/DAST and other security tests occur during the development lifecycle, gate releases and cover deployed workloads.

**Documented foundation:** STARS notes indicate SonarQube, Invicti and Tenable use, but older narrative says Legacy STARS lacked defined pre-release SAST procedures and CI/CD integration.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS uses SonarQube, Invicti and Tenable, with security assessment incorporated into its operating process.

**Limit / why not treat the next level as verified:** Legacy STARS pre-release testing and uniform CI/CD integration are contradictory/unconfirmed, so Optimal is not supported.

**Owner question:** AppSec: reconcile legacy/current practices, scan schedules, and whether builds/releases are gated.

**Supporting source:** *Static Application Security Testing / Database Audit Logging* : “STARS is being scanned through SonarQube.”

</details>

### Visibility and Analytics

**What this function asks:** whether app telemetry and workload profiles are analyzed automatically with enterprise-wide coverage.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC reports application and platform logs forwarded to Splunk and Azure analytics enabled.
- **Decision:** NAC forwards application/platform telemetry to Splunk and uses Azure logging/monitoring. Complete automated application profiling and dynamic monitoring of all dependencies require validation.
- **Need:** SOC/App team: provide application profiling, coverage inventory, alerting and log completeness.
- **Source (checklist quotation):** *Application Audit Logging / Database Audit Logging* : “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC forwards application/platform telemetry to Splunk and uses Azure logging/monitoring.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether app telemetry and workload profiles are analyzed automatically with enterprise-wide coverage.

**Documented foundation:** NAC reports application and platform logs forwarded to Splunk and Azure analytics enabled.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC forwards application/platform telemetry to Splunk and uses Azure logging/monitoring.

**Limit / why not treat the next level as verified:** Complete automated application profiling and dynamic monitoring of all dependencies require validation.

**Owner question:** SOC/App team: provide application profiling, coverage inventory, alerting and log completeness.

**Supporting source:** *Application Audit Logging / Database Audit Logging* : “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS describes Tomcat logging, Splunk and recurring audit reviews.
- **Decision:** STARS has application/Tomcat, server, security and Splunk logging with periodic review. Whether automated application profiling and cross-component analytics cover most workloads remains unverified.
- **Need:** SOC/App team: show application service health, inventory, log analytics and automation coverage.
- **Source (checklist quotation):** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS has application/Tomcat, server, security and Splunk logging with periodic review.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether app telemetry and workload profiles are analyzed automatically with enterprise-wide coverage.

**Documented foundation:** STARS describes Tomcat logging, Splunk and recurring audit reviews.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS has application/Tomcat, server, security and Splunk logging with periodic review.

**Limit / why not treat the next level as verified:** Whether automated application profiling and cross-component analytics cover most workloads remains unverified.

**Owner question:** SOC/App team: show application service health, inventory, log analytics and automation coverage.

**Supporting source:** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

</details>

### Automation and Orchestration

**What this function asks:** whether workload configuration responds automatically to environmental and security changes.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC has CI/CD-integrated security testing and some Azure-managed deployment capability.
- **Decision:** NAC uses cloud deployment automation, CI/CD security tooling and platform-managed configuration capabilities. Automated application reconfiguration based on changing operational/security risk needs demonstration.
- **Need:** DevOps/platform: identify configuration-management automation and incident-triggered application changes.
- **Source (checklist quotation):** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses cloud deployment automation, CI/CD security tooling and platform-managed configuration capabilities. **Validation dependency:** Automated application reconfiguration based on changing operational/security risk needs demonstration.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether workload configuration responds automatically to environmental and security changes.

**Documented foundation:** NAC has CI/CD-integrated security testing and some Azure-managed deployment capability.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses cloud deployment automation, CI/CD security tooling and platform-managed configuration capabilities.

**Limit / why not treat the next level as verified:** Automated application reconfiguration based on changing operational/security risk needs demonstration.

**Owner question:** DevOps/platform: identify configuration-management automation and incident-triggered application changes.

**Supporting source:** *Static Application Security Testing / SDLC Security Capabilities* : “SAST and DAST are fully implemented and automated with CI/CD pipelines. NAC uses both Invicti and Sonarqube.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS has enterprise scanning and DISC hosting, but the checklist documents no automated application configuration response.
- **Decision:** STARS has enterprise-hosted platform operations and automated/recurring security scanning. Security scan scheduling is not necessarily automated application reconfiguration; request evidence of actual application orchestration.
- **Need:** STARS app/DISC: show workflow/runbooks and evidence of automatic workload configuration adjustments.
- **Source (checklist quotation):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS has enterprise-hosted platform operations and automated/recurring security scanning. **Validation dependency:** Security scan scheduling is not necessarily automated application reconfiguration; request evidence of actual application orchestration.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether workload configuration responds automatically to environmental and security changes.

**Documented foundation:** STARS has enterprise scanning and DISC hosting, but the checklist documents no automated application configuration response.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS has enterprise-hosted platform operations and automated/recurring security scanning.

**Limit / why not treat the next level as verified:** Security scan scheduling is not necessarily automated application reconfiguration; request evidence of actual application orchestration.

**Owner question:** STARS app/DISC: show workflow/runbooks and evidence of automatic workload configuration adjustments.

**Supporting source:** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

</details>

### Governance

**What this function asks:** whether tailored application policy is automatically enforced during development, deployment and change.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC has documented development security requirements, change requests and CI/CD scanning.
- **Decision:** NAC relies on formal enterprise security, change control and CI/CD-integrated security testing within its SDLC. Automatic enforcement of all tailored development/deployment policies and dynamic pipeline updates remain unverified.
- **Need:** DevSecOps/governance: verify policy gates, mandatory approvals, violations and override records.
- **Source (checklist quotation):** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC relies on formal enterprise security, change control and CI/CD-integrated security testing within its SDLC.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether tailored application policy is automatically enforced during development, deployment and change.

**Documented foundation:** NAC has documented development security requirements, change requests and CI/CD scanning.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC relies on formal enterprise security, change control and CI/CD-integrated security testing within its SDLC.

**Limit / why not treat the next level as verified:** Automatic enforcement of all tailored development/deployment policies and dynamic pipeline updates remain unverified.

**Owner question:** DevSecOps/governance: verify policy gates, mandatory approvals, violations and override records.

**Source caveat:** The quoted row states the requirement, not implementation. **Supporting source:** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS has SSP, Agile SDLC, CMP, CCB and security SOPs.
- **Decision:** STARS uses SSP, Agile SDLC, CM/CCB, access and audit SOPs with recurring security-review requirements. Automated policy gates throughout all Legacy/3.0 releases have not been demonstrated.
- **Need:** STARS development/governance: supply gate, release, exception, and policy enforcement evidence.
- **Source (checklist quotation):** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS uses SSP, Agile SDLC, CM/CCB, access and audit SOPs with recurring security-review requirements.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether tailored application policy is automatically enforced during development, deployment and change.

**Documented foundation:** STARS has SSP, Agile SDLC, CMP, CCB and security SOPs.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS uses SSP, Agile SDLC, CM/CCB, access and audit SOPs with recurring security-review requirements.

**Limit / why not treat the next level as verified:** Automated policy gates throughout all Legacy/3.0 releases have not been demonstrated.

**Owner question:** STARS development/governance: supply gate, release, exception, and policy enforcement evidence.

**Source caveat:** The quoted row states the requirement, not implementation. **Supporting source:** *Change Control Board* : “Application Teams are required to submit Change Requests” (**requirement, not implementation; not evidence that it was implemented**).

</details>

## Data

### Data Inventory Management

**What this function asks:** whether actual enterprise data objects, not just hosting resources, are discovered and tracked automatically.

#### NAC | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** NAC's Azure subscription, SSP and CM Plan inventory cloud resources and databases/storage accounts.
- **Decision:** NAC tracks cloud storage/database resources through Azure and documents its system inventory. Resource discovery should not be conflated with automated classification or inventory of every data object.
- **Need:** Data/Azure owner: show Purview/equivalent scans, catalogs, object inventories and coverage.
- **Source (checklist quotation):** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> NAC tracks cloud storage/database resources through Azure and documents its system inventory.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether actual enterprise data objects, not just hosting resources, are discovered and tracked automatically.

**Documented foundation:** NAC's Azure subscription, SSP and CM Plan inventory cloud resources and databases/storage accounts.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. NAC tracks cloud storage/database resources through Azure and documents its system inventory.

**Limit / why not treat the next level as verified:** Resource discovery should not be conflated with automated classification or inventory of every data object.

**Owner question:** Data/Azure owner: show Purview/equivalent scans, catalogs, object inventories and coverage.

**Supporting source:** *Complete Inventory / Software Asset Inventory Automation and Reconciliation* : “The NAC system is fully cloud hosted in Azure PaaS. The inventory is documented in the Azure subscription.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS SSP, PIA, DFDs and database documentation identify SQL data stores and sensitive information types.
- **Decision:** STARS identifies sensitive data and SQL stores through SSP/PIA, data flow diagrams and infrastructure documentation. Comprehensive automated data-object discovery and enterprise-wide tracking are not evidenced.
- **Need:** STARS data owner: check actual data catalog and automated discovery coverage.
- **Source (checklist quotation):** *Network Segmentation / Privacy Impact Assessment* : “Data is stored in Microsoft SQL server (PII encrypted).”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS identifies sensitive data and SQL stores through SSP/PIA, data flow diagrams and infrastructure documentation.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether actual enterprise data objects, not just hosting resources, are discovered and tracked automatically.

**Documented foundation:** STARS SSP, PIA, DFDs and database documentation identify SQL data stores and sensitive information types.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS identifies sensitive data and SQL stores through SSP/PIA, data flow diagrams and infrastructure documentation.

**Limit / why not treat the next level as verified:** Comprehensive automated data-object discovery and enterprise-wide tracking are not evidenced.

**Owner question:** STARS data owner: check actual data catalog and automated discovery coverage.

**Supporting source:** *Network Segmentation / Privacy Impact Assessment* : “Data is stored in Microsoft SQL server (PII encrypted).”

</details>

### Data Categorization

**What this function asks:** whether data has defined classifications and consistently applied or automated labels.

#### NAC | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** NAC lists PII/privacy protection and an identity-assurance crosswalk, without a documented data classification/labeling system.
- **Decision:** NAC documents protected/PII data with security and privacy requirements. Consistent automated labeling and enforcement of a defined classification taxonomy are unverified.
- **Need:** Data/privacy owner: provide category taxonomy, labeling tools, and enforcement rules.
- **Source (checklist quotation):** *PII Storage and Protection* : “All PII on the Azure NAC subscription is fully protected and encrypted.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> NAC documents protected/PII data with security and privacy requirements.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data has defined classifications and consistently applied or automated labels.

**Documented foundation:** NAC lists PII/privacy protection and an identity-assurance crosswalk, without a documented data classification/labeling system.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. NAC documents protected/PII data with security and privacy requirements.

**Limit / why not treat the next level as verified:** Consistent automated labeling and enforcement of a defined classification taxonomy are unverified.

**Owner question:** Data/privacy owner: provide category taxonomy, labeling tools, and enforcement rules.

**Supporting source:** *PII Storage and Protection* : “All PII on the Azure NAC subscription is fully protected and encrypted.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS PIA identifies PII and business/financial data types plus associated handling requirements.
- **Decision:** STARS PIA identifies categories of PII and financial/business data requiring special handling. Automated tiered data labeling across the enterprise has not been demonstrated.
- **Need:** Privacy/data owner: confirm data categories and any enforced labels/classification workflow.
- **Source (checklist quotation):** *Change Control Board / Privacy Impact Assessment* : “STARS collects the name, address, applicant's social security number, birth date”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS PIA identifies categories of PII and financial/business data requiring special handling.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data has defined classifications and consistently applied or automated labels.

**Documented foundation:** STARS PIA identifies PII and business/financial data types plus associated handling requirements.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS PIA identifies categories of PII and financial/business data requiring special handling.

**Limit / why not treat the next level as verified:** Automated tiered data labeling across the enterprise has not been demonstrated.

**Owner question:** Privacy/data owner: confirm data categories and any enforced labels/classification workflow.

**Supporting source:** *Change Control Board / Privacy Impact Assessment* : “STARS collects the name, address, applicant's social security number, birth date”

</details>

### Data Availability

**What this function asks:** whether data has backups, highly available access and dynamic availability based on user/entity need.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC uses Azure-managed databases/storage and lists a Database Backup requirement.
- **Decision:** NAC uses managed Azure data services capable of redundancy, backup and resilient access. Actual data-store backup, geo-redundancy and historical access must be confirmed for NAC workloads.
- **Need:** Azure/data owner: inspect redundancy/geo-replication, backup policy, restore tests and actual RPO/RTO.
- **Source (checklist quotation):** *Database Backup* : “Geo-redundant backup should be enabled for PaaS database instances” (**requirement, not implementation; not evidence that it was implemented**).

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC uses managed Azure data services capable of redundancy, backup and resilient access. **Validation dependency:** Actual data-store backup, geo-redundancy and historical access must be confirmed for NAC workloads.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data has backups, highly available access and dynamic availability based on user/entity need.

**Documented foundation:** NAC uses Azure-managed databases/storage and lists a Database Backup requirement.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC uses managed Azure data services capable of redundancy, backup and resilient access.

**Limit / why not treat the next level as verified:** Actual data-store backup, geo-redundancy and historical access must be confirmed for NAC workloads.

**Owner question:** Azure/data owner: inspect redundancy/geo-replication, backup policy, restore tests and actual RPO/RTO.

**Source caveat:** The quoted row states the requirement, not implementation. **Supporting source:** *Database Backup* : “Geo-redundant backup should be enabled for PaaS database instances” (**requirement, not implementation; not evidence that it was implemented**).

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS contingency material describes scheduled backups, offsite storage/DR, recovery objectives and clustered application components.
- **Decision:** STARS documents database backups, offsite/disaster recovery, recovery objectives and clustered components. Whether every applicable data store provides tested high availability and dynamic entity-specific access is unverified.
- **Need:** DISC/data owner: confirm database HA architecture and restore-test outcomes.
- **Source (checklist quotation):** *Static Application Security Testing / Contingency Plan implementation narrative* : “FNS leverages services provided by DISC to conduct backups of user-level and system-level information”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS documents database backups, offsite/disaster recovery, recovery objectives and clustered components. **Validation dependency:** Whether every applicable data store provides tested high availability and dynamic entity-specific access is unverified.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data has backups, highly available access and dynamic availability based on user/entity need.

**Documented foundation:** STARS contingency material describes scheduled backups, offsite storage/DR, recovery objectives and clustered application components.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS documents database backups, offsite/disaster recovery, recovery objectives and clustered components.

**Limit / why not treat the next level as verified:** Whether every applicable data store provides tested high availability and dynamic entity-specific access is unverified.

**Owner question:** DISC/data owner: confirm database HA architecture and restore-test outcomes.

**Supporting source:** *Static Application Security Testing / Contingency Plan implementation narrative* : “FNS leverages services provided by DISC to conduct backups of user-level and system-level information”

</details>

### Data Access

**What this function asks:** whether data access is automatically least-privilege and responsive to identity, device, data and time attributes.

#### NAC | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** NAC cites Azure AD, SSO, private endpoints and database access protections.
- **Decision:** NAC uses enterprise identity, least-privilege controls and private cloud data connectivity. Access decisions using combined identity, device, application, data-category and temporal risk attributes have not been established.
- **Need:** Data/ICAM/Azure: test data-plane roles, access approvals, expiration, and contextual conditions.
- **Source (checklist quotation):** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> NAC uses enterprise identity, least-privilege controls and private cloud data connectivity.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data access is automatically least-privilege and responsive to identity, device, data and time attributes.

**Documented foundation:** NAC cites Azure AD, SSO, private endpoints and database access protections.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. NAC uses enterprise identity, least-privilege controls and private cloud data connectivity.

**Limit / why not treat the next level as verified:** Access decisions using combined identity, device, application, data-category and temporal risk attributes have not been established.

**Owner question:** Data/ICAM/Azure: test data-plane roles, access approvals, expiration, and contextual conditions.

**Supporting source:** *Limiting Public Access* : “No part of the NAC subscription is publicly accessible due to vNet and APIM configurations.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS says data access is role-based, production SQL accounts are limited to DBAs/support and privileged access needs approval.
- **Decision:** STARS uses eAuthentication, application RBAC, restricted production SQL access and formal administrator approvals. Automated contextual data authorization across all required risk dimensions is not demonstrated.
- **Need:** STARS data/ICAM: verify actual data access entitlements, automated reviews, and conditions.
- **Source (checklist quotation):** *Cloud Platform Hardening* : “There are no end-user accounts on the Production STARS SQL Servers.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS uses eAuthentication, application RBAC, restricted production SQL access and formal administrator approvals.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data access is automatically least-privilege and responsive to identity, device, data and time attributes.

**Documented foundation:** STARS says data access is role-based, production SQL accounts are limited to DBAs/support and privileged access needs approval.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS uses eAuthentication, application RBAC, restricted production SQL access and formal administrator approvals.

**Limit / why not treat the next level as verified:** Automated contextual data authorization across all required risk dimensions is not demonstrated.

**Owner question:** STARS data/ICAM: verify actual data access entitlements, automated reviews, and conditions.

**Supporting source:** *Cloud Platform Hardening* : “There are no end-user accounts on the Production STARS SQL Servers.”

</details>

### Data Encryption

**What this function asks:** whether applicable data is encrypted in transit, at rest and, where possible, in use with governed keys.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC's Encryption in Transit row is Fully Implemented; the Encryption at Rest row is marked Planned but its narrative says databases/storage accounts are encrypted using Microsoft-managed keys.
- **Decision:** NAC describes HTTPS/TLS for application traffic and encryption for Azure-managed databases/storage using Microsoft-managed keys. Reconcile the 'Planned' encryption-at-rest row with the asserted configuration and confirm resource-wide coverage/key lifecycle.
- **Need:** Azure/data owner: verify encryption settings for every store/connection, key management and document why At Rest status says Planned.
- **Source (checklist quotation):** *Encryption at Rest* : “All databases and storage accounts were confirmed to be configured for encryption at rest.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC describes HTTPS/TLS for application traffic and encryption for Azure-managed databases/storage using Microsoft-managed keys.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether applicable data is encrypted in transit, at rest and, where possible, in use with governed keys.

**Documented foundation:** NAC's Encryption in Transit row is Fully Implemented; the Encryption at Rest row is marked Planned but its narrative says databases/storage accounts are encrypted using Microsoft-managed keys.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC describes HTTPS/TLS for application traffic and encryption for Azure-managed databases/storage using Microsoft-managed keys.

**Limit / why not treat the next level as verified:** Reconcile the 'Planned' encryption-at-rest row with the asserted configuration and confirm resource-wide coverage/key lifecycle.

**Owner question:** Azure/data owner: verify encryption settings for every store/connection, key management and document why At Rest status says Planned.

**Supporting source:** *Encryption at Rest* : “All databases and storage accounts were confirmed to be configured for encryption at rest.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS narrative says PII/SQL data is encrypted; dedicated Encryption at Rest is marked Not Applicable and Encryption in Transit Partially Implemented.
- **Decision:** STARS states PII/data protections include encryption at rest and TLS/IPsec/SQL encryption for connections. At-rest row 'N/A' conflicts with narrative and transit row is Partial; cannot treat full coverage as confirmed.
- **Need:** DISC/data owner: reconcile statuses and enumerate database/file/backup encryption and internal data transports.
- **Source (checklist quotation):** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS states PII/data protections include encryption at rest and TLS/IPsec/SQL encryption for connections.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether applicable data is encrypted in transit, at rest and, where possible, in use with governed keys.

**Documented foundation:** STARS narrative says PII/SQL data is encrypted; dedicated Encryption at Rest is marked Not Applicable and Encryption in Transit Partially Implemented.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS states PII/data protections include encryption at rest and TLS/IPsec/SQL encryption for connections.

**Limit / why not treat the next level as verified:** At-rest row 'N/A' conflicts with narrative and transit row is Partial; cannot treat full coverage as confirmed.

**Owner question:** DISC/data owner: reconcile statuses and enumerate database/file/backup encryption and internal data transports.

**Supporting source:** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

</details>

### Visibility and Analytics

**What this function asks:** whether data access, usage, categorization and risk are visible and correlated.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC forwards cloud/application/database-related logs to Splunk, with Azure Defender configuration visibility.
- **Decision:** NAC documents Azure security telemetry, database/application logging and centralized Splunk monitoring. Data-object lifecycle, categorization-aware analytics and predictive usage-risk visibility need separate confirmation.
- **Need:** Data/SOC: enumerate data access, classification and database audit signals and correlations.
- **Source (checklist quotation):** *Application Audit Logging / Database Audit Logging* : “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC documents Azure security telemetry, database/application logging and centralized Splunk monitoring.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data access, usage, categorization and risk are visible and correlated.

**Documented foundation:** NAC forwards cloud/application/database-related logs to Splunk, with Azure Defender configuration visibility.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC documents Azure security telemetry, database/application logging and centralized Splunk monitoring.

**Limit / why not treat the next level as verified:** Data-object lifecycle, categorization-aware analytics and predictive usage-risk visibility need separate confirmation.

**Owner question:** Data/SOC: enumerate data access, classification and database audit signals and correlations.

**Supporting source:** *Application Audit Logging / Database Audit Logging* : “The NAC Production environment is fully configured for all logs to be forwarded to Splunk.”

</details>

#### STARS | <u>**INITIAL**</u>

- **Maturity level:** **Initial**, preliminary best-fit.
- **Found:** STARS logs SQL/application events and forwards some telemetry to Splunk, but notes some database events remain local/not routinely reviewed.
- **Decision:** STARS logs SQL/application events with some forwarding to Splunk, but some database records stay local. Incomplete central data audit visibility and lack of established data-centric correlation limit confidence in Advanced.
- **Need:** DISC/DBA/SOC: inventory source events, local-only SQL logs, review cadence and forwarded data-access detections.
- **Source (checklist quotation):** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

**Excel-ready note**

> **<u>INITIAL</u>**
>
> STARS logs SQL/application events with some forwarding to Splunk, but some database records stay local.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data access, usage, categorization and risk are visible and correlated.

**Documented foundation:** STARS logs SQL/application events and forwards some telemetry to Splunk, but notes some database events remain local/not routinely reviewed.

**Enterprise-aware interpretation:** The Initial level is a **working best fit** in the system plus inherited enterprise environment. STARS logs SQL/application events with some forwarding to Splunk, but some database records stay local.

**Limit / why not treat the next level as verified:** Incomplete central data audit visibility and lack of established data-centric correlation limit confidence in Advanced.

**Owner question:** DISC/DBA/SOC: inventory source events, local-only SQL logs, review cadence and forwarded data-access detections.

**Supporting source:** *Security Information Event Monitoring / Application Audit Logging* : “STARS Legacy has been onboarded to Splunk and the Threat Hunting Program.”

</details>

### Automation and Orchestration

**What this function asks:** whether enterprise data policies automate the complete data security lifecycle.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC benefits from managed Azure services and platform security logging/encryption.
- **Decision:** NAC benefits from Azure-managed backup/encryption capabilities, centralized monitoring and platform policy mechanisms. Automated data categorization, DLP and risk-driven lifecycle remediation have not been demonstrated.
- **Need:** Data governance/Azure: show automated classification, DLP, retention, lifecycle and policy-remediation workflows.
- **Source (checklist quotation):** *Encryption at Rest* : “All databases and storage accounts were confirmed to be configured for encryption at rest.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC benefits from Azure-managed backup/encryption capabilities, centralized monitoring and platform policy mechanisms. **Validation dependency:** Automated data categorization, DLP and risk-driven lifecycle remediation have not been demonstrated.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether enterprise data policies automate the complete data security lifecycle.

**Documented foundation:** NAC benefits from managed Azure services and platform security logging/encryption.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC benefits from Azure-managed backup/encryption capabilities, centralized monitoring and platform policy mechanisms.

**Limit / why not treat the next level as verified:** Automated data categorization, DLP and risk-driven lifecycle remediation have not been demonstrated.

**Owner question:** Data governance/Azure: show automated classification, DLP, retention, lifecycle and policy-remediation workflows.

**Supporting source:** *Encryption at Rest* : “All databases and storage accounts were confirmed to be configured for encryption at rest.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS lists enterprise backup, scanning, and central logging.
- **Decision:** STARS inherits DISC/CEC-backed backup, logging and security scanning for its data environment. Continuous enterprise data lifecycle policy enforcement, automated DLP and classification orchestration require confirmation.
- **Need:** DISC/data governance: identify data-retention, DLP, labeling and automated policy-action mechanisms.
- **Source (checklist quotation):** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS inherits DISC/CEC-backed backup, logging and security scanning for its data environment. **Validation dependency:** Continuous enterprise data lifecycle policy enforcement, automated DLP and classification orchestration require confirmation.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether enterprise data policies automate the complete data security lifecycle.

**Documented foundation:** STARS lists enterprise backup, scanning, and central logging.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS inherits DISC/CEC-backed backup, logging and security scanning for its data environment.

**Limit / why not treat the next level as verified:** Continuous enterprise data lifecycle policy enforcement, automated DLP and classification orchestration require confirmation.

**Owner question:** DISC/data governance: identify data-retention, DLP, labeling and automated policy-action mechanisms.

**Supporting source:** *PKI Management* : “the STARS information system is fully hosted at the DISC environment.”

</details>

### Governance

**What this function asks:** whether data lifecycle policy is documented, consistently enforced and dynamically updated.

#### NAC | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** NAC has privacy/security requirements, SSP/CM Plan and application/data protection controls.
- **Decision:** NAC data controls are covered by enterprise security/privacy requirements, Azure policy and access/encryption governance. Automated enforcement across every stage of the data lifecycle remains unverified.
- **Need:** Data governance owner: verify policy coverage, exception approvals and automated enforcement.
- **Source (checklist quotation):** *PII Storage and Protection* : “All PII on the Azure NAC subscription is fully protected and encrypted.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> NAC data controls are covered by enterprise security/privacy requirements, Azure policy and access/encryption governance.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data lifecycle policy is documented, consistently enforced and dynamically updated.

**Documented foundation:** NAC has privacy/security requirements, SSP/CM Plan and application/data protection controls.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. NAC data controls are covered by enterprise security/privacy requirements, Azure policy and access/encryption governance.

**Limit / why not treat the next level as verified:** Automated enforcement across every stage of the data lifecycle remains unverified.

**Owner question:** Data governance owner: verify policy coverage, exception approvals and automated enforcement.

**Supporting source:** *PII Storage and Protection* : “All PII on the Azure NAC subscription is fully protected and encrypted.”

</details>

#### STARS | <u>**ADVANCED**</u>

- **Maturity level:** **Advanced**, preliminary best-fit.
- **Found:** STARS has a PIA, SSP, Access Control and Audit SOPs, and backup/security requirements.
- **Decision:** STARS relies on a PIA, SSP, Access Control SOP, Audit SOP and recovery requirements for information handling. Dynamic automated unified data governance enterprise-wide remains unverified.
- **Need:** Privacy/data owner: produce policy mappings, periodic reviews and automated enforcement evidence.
- **Source (checklist quotation):** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

**Excel-ready note**

> **<u>ADVANCED</u>**
>
> STARS relies on a PIA, SSP, Access Control SOP, Audit SOP and recovery requirements for information handling.

<details>
<summary><strong>Manager walkthrough: criterion and mapping</strong></summary>

**Criterion:** whether data lifecycle policy is documented, consistently enforced and dynamically updated.

**Documented foundation:** STARS has a PIA, SSP, Access Control and Audit SOPs, and backup/security requirements.

**Enterprise-aware interpretation:** The Advanced level is a **working best fit** in the system plus inherited enterprise environment. STARS relies on a PIA, SSP, Access Control SOP, Audit SOP and recovery requirements for information handling.

**Limit / why not treat the next level as verified:** Dynamic automated unified data governance enterprise-wide remains unverified.

**Owner question:** Privacy/data owner: produce policy mappings, periodic reviews and automated enforcement evidence.

**Supporting source:** *Encryption in Transit / PII Storage and Protection* : “All PII data is encrypted at rest and in transit.”

</details>

---

## Questions for the team call

**First ask what can be answered from the checklist or during a read-only Azure check, then ask the owning ICAM, DISC/CEC, SOC or development team to demonstrate inherited controls. A verbal 'we have the tool' is not proof of the required function.**

### Immediate decision-changing questions

1. **NAC Devices Optimal:** Which Defender plans, Azure policies and automated enforcement/remediation cover the PaaS resources? What evidence demonstrates each CISA Optimal characteristic?
2. **Device Resource Access (both):** Does an actual access policy check device identity, compliance, certificate or device risk? Where can we see the policy and resulting sign-in decisions?
3. **STARS hosted controls:** Which Linux/Windows servers are covered by Tanium, Defender, Tenable and automated patching? Which are manual exceptions?
4. **Identity Advanced:** Does ICAM perform dynamic risk analysis, correlate identity telemetry and automatically provision/deprovision all in-scope STARS/NAC access?
5. **NAC application testing Optimal:** Are SonarQube and Invicti currently integrated with all relevant release pipelines, and are scans automatic on the documented triggers?
6. **STARS traffic/data encryption:** Why is Encryption in Transit Partial and Encryption at Rest N/A despite the encrypted-data narrative? Is internal AJP protected?

### Full call agenda by owner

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

## Evidence to bring to the review

1. **NAC:** Azure Policy compliance export, Defender resource coverage and recommendations, Entra Conditional Access and sign-in evidence (if authorized), networking diagram, current SonarQube/Invicti runs.
2. **STARS:** ICAM device-posture and deprovisioning evidence, host/agent inventory by OS, patch exception list, current DMZ/WAF diagram, encrypted-transport matrix, SQL-to-Splunk logging matrix.
3. **Both:** Access approval and expiry process, supplier/software inventory, data categorization policy and the latest documented enterprise control inheritance matrix.

## Checklist inconsistencies and source cautions

- This document maps the security-engineering checklist narrative to CISA ZTMM v2 functions. Some same excerpts appear under more than one function because one documented control is relevant to several capabilities. The **Decision** and **Need** explain why that does not automatically support every maturity characteristic.
- If a Source excerpt is **requirement only**, it identifies the row used for investigation and is explicitly **not evidence of implementation**.
- STARS source narratives contain internal inconsistencies, including encryption control statuses, least privilege and endpoint AV applicability, and Legacy STARS SAST/CI/CD history. Those are open validation items, not claims that the control is absent.
- Confirm checklist quotations against the latest workbook before using them in an external audit or formal attestation; these are transcribed short excerpts from the provided screenshots. Quotes do not replace reviewing complete artifacts and date-scoped enterprise evidence.



## Evidence review status

**37 functions and 74 individual working maturity placements.** Rating counts: **17 Initial, 52 Advanced, 5 Optimal.** These are starting positions for discussion, not certified final ratings. Where documentation or provider evidence contradicts a proposed high level, retain the checklist fact, ask the owner and revise the maturity cell rather than defend an assumption.

**Calibration reminder:** The manager's previous session suggested Initial for external-user authentication, Advanced for most enterprise-governed capabilities, and selected NAC Optimal scores for controls abstracted by PaaS. This document restores that baseline while keeping specific validation items visible.