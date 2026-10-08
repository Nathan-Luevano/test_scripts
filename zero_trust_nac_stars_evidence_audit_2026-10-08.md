# NAC and STARS: CISA Zero Trust Maturity Assessment

> **Identity pillar | Working draft for Mike | Updated October 8, 2026**

## Scope and assessment approach

This file is being rebuilt one pillar at a time. **Identity is complete for discussion. Devices, Networks, Applications/Workloads and Data will be added after review.**

These are enterprise-aware **preliminary best-fit** ratings. Documented USDA/ICAM, CEC/eAuthentication, Azure and other inherited controls count where applicable. A product's capability or enterprise ownership alone does not establish that the exact CISA maturity characteristic is enforced.

- **Excel-ready note:** Descriptive text for the maturity/notes column. It states implemented or reported controls without using phrases such as "I chose this level because."
- **Checklist excerpt:** Direct checklist language wherever available, distinguished from team clarifications and policy requirements.
- **Explanation:** The exact CISA capability being evaluated and the distinction between documented evidence and outstanding confirmation.
- **Provisional:** The proposed maturity level is a meeting baseline and needs confirmation of at least one defining characteristic before final sign-off.

**Framework:** [CISA Zero Trust Maturity Model v2](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf), Identity pillar (Table 2).

## Identity maturity summary

| Function | NAC maturity | STARS maturity |
|---|---|---|
| Authentication | **Initial** | **Initial** |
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

#### NAC | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> NAC authentication is integrated with USDA enterprise identity services, including Azure AD, CEC/eAuthentication, and ICAM. The checklist documents SSO with PIV-based authentication for access to the NAC Azure environment. ICAM/eAuthentication also supports phishing-resistant MFA. These centrally managed controls provide stronger authentication without requiring a separate NAC-managed authentication system. The authentication methods enforced across all applicable user populations, including any external users and exceptions, require confirmation before establishing Advanced maturity.

**Checklist evidence:** **SSO for Cloud Access:** “All access to Azure NAC environment is through SSO using PIV cards.”

**Manager walkthrough:** The checklist directly associates NAC Azure access with enterprise SSO and PIV, a phishing-resistant authentication method. The clarification about ICAM/eAuth strengthens the enterprise context. However, the CISA Advanced requirement applies to all applicable identities. We need a population-by-population confirmation, including exceptions and external access, before elevating the level.

#### STARS | **<u>INITIAL</u>**

**Excel-ready note**

> **INITIAL**
>
> STARS authentication is managed through USDA enterprise identity services, including CEC Enterprise Active Directory, eAuthentication, ICAM, and PIV/LincPass for applicable users. eAuthentication supports phishing-resistant MFA, while the checklist also identifies alternative authentication arrangements for certain users awaiting LincPass. STARS therefore benefits from enterprise authentication controls, although consistent enforcement of phishing-resistant MFA across internal, external, and other applicable user populations has not yet been confirmed.

**Checklist evidence:** **Cloud Platform Hardening:** “Identification and authentication for STARS is implemented by the USDA Client Experience Center (CEC) Enterprise Active Directory (EAD).”

**Manager walkthrough:** The checklist documents enterprise EAD/eAuthentication/PIV and also describes a username/password arrangement for users awaiting LincPass. The existence of phishing-resistant methods is clear, but whether the mechanism is enforced for every STARS user is not. The currently proposed Initial level reflects that unresolved scope.

**Question for the team:** Can ICAM confirm whether every applicable NAC and STARS user is required to use phishing-resistant MFA, or whether some populations can authenticate through other mechanisms?

---

### 2. Identity Stores

**What CISA requires:** Advanced calls for secure consolidation and integration of self-managed and hosted identity stores. Optimal calls for appropriate integration of identity stores across partners and environments.

#### NAC | **<u>OPTIMAL</u>** (provisional)

**Excel-ready note**

> **OPTIMAL**
>
> NAC primarily relies on centralized USDA enterprise identity services through Azure AD and CEC/eAuthentication rather than a separately documented application-managed authentication store. Its Azure PaaS/serverless architecture supports integration with enterprise identity services without requiring the application to maintain its own human-credential infrastructure. Authentication is enforced through enterprise SSO. The checklist does not identify a separate NAC-managed human credential repository; however, the existence and management of local database, service, or administrative identities should be confirmed to validate integration across all applicable environments.

**Checklist evidence:** **SSO for Cloud Access:** “Fully inherited from Azure AAD as well as CEC/eAuth.”

**Manager walkthrough:** The evidence documents enterprise integration and does not identify a separate NAC human credential store. That supports a high best-fit level in the NAC architecture. The Optimal placement is provisional: serverless hosting alone is not proof that database, service, local and partner identity stores are all appropriately integrated.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS uses centrally managed enterprise identity services, including EAD, USDA eAuthentication, and ICAM, for user authentication. Application-specific roles and permissions are maintained within the FNS Common DB, providing authorization functionality in conjunction with enterprise authentication. This demonstrates integration between enterprise identity services and application-level access management. Additional validation is needed to determine whether SQL Server, Linux, service, or other locally managed identities remain separate from the enterprise identity lifecycle.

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
> NAC inherits enterprise identity and authentication controls through Azure AD and ICAM/eAuthentication. The NAC Enterprise Architecture Crosswalk documents evaluation of identity, authentication, and federation assurance levels. Additionally, access for FNA users is subject to the enterprise CISO VPN controls, which the team identified as an automated access mechanism. Together, these provide centrally managed authentication and access-control mechanisms. Whether automated identity-risk analysis and dynamic rules are used to modify NAC access decisions remains to be confirmed with ICAM.

**Checklist evidence:** **Identity Risk Profile:** “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

**Manager walkthrough:** The crosswalk and enterprise IAM controls demonstrate formal identity assurance. The CISO VPN annotation adds an automated enterprise access control for the FNA population. But identity assurance and automated network access do not in themselves establish automated risk scoring; we need the ICAM mechanism and examples of dynamic enforcement.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS inherits identity assurance and authentication controls through enterprise ICAM/eAuthentication services and has documented IAL2/AAL2 requirements for applicable users. FNA user access also benefits from enterprise CISO VPN controls, as identified during the assessment discussion. These provide a centralized foundation for identity assurance and access enforcement. Confirmation is required that enterprise identity-risk signals are evaluated through automated analysis and dynamic rules before Advanced maturity can be substantiated.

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
> NAC uses enterprise-managed identity services and access controls, with application access subject to security control requirements and organizational authorization processes. Changes to the application environment are subject to formal Change Control Board review and approved change requests, providing oversight of security-relevant configuration and access-control changes. Enterprise authentication is centrally enforced rather than maintained through application-local credentials. The extent of need-based, session-limited authorization for individual resources and privileged operations requires confirmation.

**Checklist evidence:** **Least Privilege for IAM:** “NAC application access will be tested as part of the assessment AC controls.”

**Manager walkthrough:** Enterprise SSO and formal changes help support access governance, but do not prove session-scoped authorization. The NAC checklist says access will be tested under AC controls. CCB requirements address change oversight, which is related but not interchangeable with the CISA Advanced access-management condition.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS enforces role-based authorization through permissions maintained within the FNS Common DB. Access to production SQL Server accounts is restricted to authorized database administrators and support personnel, with privileged account requests requiring formal approval through the FNS-574 process. Application and infrastructure changes are also governed through established Change Control Board procedures. These mechanisms establish structured, need-based access restrictions and formal authorization oversight. Session-specific access controls and time-limited privileges have not been verified.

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
> NAC uses Azure platform logging and centralized security monitoring through the enterprise Splunk environment. The checklist reports that NAC production logs are forwarded to Splunk and analyzed in real time. This provides automated analysis and centralized visibility into the system's reported operational and security activity. The specific identity-event sources, correlation rules, and user-behavior analytics applied to NAC should be confirmed to establish the full scope of the inherited monitoring capability.

**Checklist evidence:** **Security Information Event Monitoring:** “NAC Prod is fully integrated with Splunk. All logs are forwarded and are being analyzed in real-time by Splunk.”

**Manager walkthrough:** NAC has the strongest direct evidence in this function because the checklist expressly reports real-time analysis in Splunk. To map the identity-specific Advanced criterion precisely, we still need to know whether Entra/ICAM sign-in, privileged and other identity-event types are part of that analysis.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS generates audit records for user and application activity and uses centralized enterprise logging and monitoring capabilities, including Splunk. Security-relevant events are reviewed through established audit and monitoring processes, with supporting services managed by enterprise security personnel. These controls provide centralized visibility into STARS activity. Automated correlation of identity events and comprehensive user-behavior analytics have not been independently confirmed.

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
> NAC inherits centralized authentication and identity-management services from Azure AD and CEC/eAuthentication. These services provide the enterprise integration through which application access and account management are administered. The checklist also identifies application-team responsibility for managing NAC personnel accounts and contains an automated access-revocation requirement. The extent of automated provisioning, deprovisioning, privilege changes, and service-identity lifecycle orchestration requires confirmation from ICAM.

**Checklist evidence:** **Automated Access Revocation:** “Deprecated accounts are not currently present on the system. NAC is responsible for managing NAC team members.”

**Manager walkthrough:** Enterprise integration is the starting basis, but the NAC entry is not evidence that all account lifecycle operations are automated. In particular, a requirement for automated revocation is not proof that it operates. To support Advanced, the team should demonstrate a joiner/mover/leaver case and service-account handling.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS inherits centralized account-management capabilities through EAD and ICAM. The checklist describes enterprise account controls integrated with USDA personnel processes, including automatic account disabling following personnel termination. These capabilities provide an enterprise-managed identity lifecycle mechanism rather than requiring every identity action to be performed independently within STARS. Further validation is required to establish whether application-specific permissions, privileged accounts, and service identities are included in automated lifecycle orchestration.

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
> NAC identity governance is supported by USDA enterprise identity requirements, Azure AD/CEC eAuthentication integration, access-control requirements, and documented security engineering processes. Identity assurance requirements are evaluated through the NAC Enterprise Architecture Crosswalk, while changes to application configurations are subject to established change-control procedures. These mechanisms provide centralized policy oversight and formal governance rather than independently maintained application-local identity processes. The automation and frequency of enterprise identity-policy updates should be confirmed with ICAM.

**Checklist evidence:** **Identity Risk Profile:** “The NAC EA Crosswalk has been completed. Additionally, the IAL, AAL and FAL have been determined and evaluated.”

**Manager walkthrough:** Formal enterprise integration and the NAC identity-assurance crosswalk establish policy governance. The working Advanced rating relies on the broader inherited enterprise program; the checklist does not directly demonstrate automated periodic policy changes. ICAM should confirm that aspect.

#### STARS | **<u>ADVANCED</u>** (provisional)

**Excel-ready note**

> **ADVANCED**
>
> STARS identity governance is supported by USDA enterprise ICAM requirements, the Access Control SOP, digital identity-assurance documentation, application role definitions, and formal authorization processes. Privileged and database access is restricted through documented approvals, while application and infrastructure changes follow established change-control procedures. These controls establish enterprise and application-level governance of identity and access. Periodic automated policy updates and continuous enforcement across all applicable identities remain subject to confirmation.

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
| STARS app / DISC | FNS Common DB role management, DB/OS/service identities, termination workflow, privileged access approvals |
| SOC / Splunk | Identity-related log sources, analytics detections, correlation rules and review coverage for NAC and STARS |

## Checklist provenance and limits

The quoted excerpts have been transcribed from the NAC and STARS security engineering checklist material reviewed in this conversation. Some source narratives describe **checklist requirements** or **reported configurations**, which have not been independently tested against current production settings. The notes about phishing-resistant ICAM/eAuthentication, CISO VPN, and CCB came from the working-session annotations and are **not attributed to checklist quotations unless the excerpt explicitly supports them**.

**Do not turn provisional ratings into final attestations until the defining CISA behavior and the scope of inherited enterprise controls are confirmed.** The draft distinguishes missing confirmation from an absent security control.

## Next review

**Next pillar: Devices.** After approval, append Devices to this same file without replacing the reviewed Identity section.
