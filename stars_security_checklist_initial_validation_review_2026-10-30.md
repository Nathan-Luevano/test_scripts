# STARS Initial Validation Results: 50-Control Checklist Review

**Prepared:** 2026-10-30 | **Current hosting:** FNA Azure VMware Solution (AVS) | **Scope:** Initial Validation Results column only

> **WORKING DRAFT, NOT AN EXECUTED VALIDATION.** Current screenshots `IMG_6932.jpeg`–`IMG_6945.jpeg` show **14 existing reviewer entries (controls 2–15)** and **36 proposed entries for blank cells (control 1 and controls 16–50)**. Do not overwrite previously completed entries. These proposed entries require reviewer approval and current configuration evidence. Recorded statuses come from the screenshot, not an independent assessment.

## Critical interpretation rules

- STARS is presently hosted on **FNA AVS, not DISC PaaS**. Old DISC references in the implementation text can be historical or separately inherited controls; validate applicability.
- Azure AVS platform resources, NSX, vCenter, guest operating systems, databases, and application infrastructure have distinct security owners. Azure Resource Graph is not a complete guest VMware inventory.
- The WAF row's original reviewer correctly noted that Cisco ASA/perimeter firewalls do not demonstrate an enforcing **Layer 7 WAF** covering STARS, OSA and ORA.
- Default AVS vSAN datastore encryption does not prove database-level SQL Server TDE, application data encryption, TLS on internal flows, or tested SQL backup recovery.
- Splunk collection of some application logs does not prove guest OS, database audit, platform syslog, detection rules, or retention across all environments.
- Where a Fully Implemented row contains content for an unrelated control, use a targeted evidence request instead of automatically reducing or approving the status.

## Control-by-control register

| # | Control | Status reported | PDF page / screenshot | Initial Validation Results | Evidence concern |
|---|---|---|---|---|---|
| 1 | Complete Inventory | Fully Implemented | p.1, `IMG_6932.jpeg` | **Draft below** | The STARS implementation narrative describes applications and users rather than a current AVS system-component inventory. |
| 2 | Network Architecture | Partially Implemented | p.1, `IMG_6932.jpeg` | **Existing, preserve** | Network Architecture Diagram review request for current AVS topology. |
| 3 | Auditable Events Form | Partially Implemented | p.1, `IMG_6932.jpeg` | **Existing, preserve** | Auditable Events Form completed in 2023; reviewer requests application-team updates. |
| 4 | Data Flow Diagrams | Partially Implemented | p.2, `IMG_6933.jpeg` | **Existing, preserve** | Current Data Flow Diagram from Additional Evidence requested. |
| 5 | Network Segmentation | Partially Implemented | p.2, `IMG_6933.jpeg` | **Existing, preserve** | Old DISC network wording requires updated FNA AVS location and segmentation details. |
| 6 | Use of GFE for Application Development | Partially Implemented | p.2, `IMG_6933.jpeg` | **Existing, preserve** | Confirmation requested that GFE is used for STARS development/maintenance. |
| 7 | Change Control Board | Fully Implemented | p.3, `IMG_6934.jpeg` | **Existing, preserve** | Reviewer references approved change request and recommends Fully Implemented. |
| 8 | Encryption in Transit | Partially Implemented | p.3, `IMG_6934.jpeg` | **Existing, preserve** | Reviewer seeks confirmation of TLS 1.2/1.3 implementation and any update timeline. |
| 9 | Encryption at Rest | Partially Implemented | p.3, `IMG_6934.jpeg` | **Existing, preserve** | Reviewer seeks timeline for remaining data-at-rest encryption. |
| 10 | PKI Management | Partially Implemented | p.4, `IMG_6935.jpeg` | **Existing, preserve** | Reviewer asks whether STARS PII is protected with customer-managed keys. |
| 11 | VM/Server Hardening | Fully Implemented | p.4, `IMG_6935.jpeg` | **Existing, preserve** | Reviewer documents five STARS VMs onboarded to Nessus; check current asset scope. |
| 12 | Cloud Platform Hardening | Partially Implemented | p.4, `IMG_6935.jpeg` | **Existing, preserve** | Reviewer requests CIS/ASC baseline confirmation for STARS on FNA AVS. |
| 13 | Cloud Service Offerings | Partially Implemented | p.5, `IMG_6936.jpeg` | **Existing, preserve** | Reviewer asks whether any non-Azure cloud services are in scope. |
| 14 | Firewall/IDS/IPS | Partially Implemented | p.5, `IMG_6936.jpeg` | **Existing, preserve** | Reviewer asks for current AVS firewall/IDS controls and a new network architecture diagram. |
| 15 | Web Application Firewall | Fully Implemented | p.6, `IMG_6937.jpeg` | **Existing, preserve** | Reviewer notes Cisco ASA perimeter firewalls but cannot confirm a true WAF covering STARS/OSA/ORA. |
| 16 | Least Privilege for IAM | Fully Implemented | p.6, `IMG_6937.jpeg` | **Draft below** | STARS's Access Control SOP describes application-role least privilege, but active permissions and approval evidence have not been verified. |
| 17 | SSO for Cloud Access (P Accounts) | Fully Implemented | p.6, `IMG_6937.jpeg` | **Draft below** | The implementation cell describes Tenable scanning rather than privileged cloud sign-in. |
| 18 | Platform Audit Logging | Fully Implemented | p.6, `IMG_6937.jpeg` | **Draft below** | The narrative references centralized platform auditing without identifying all current FNA AVS event sources. |
| 19 | Host Audit Logging | Fully Implemented | p.7, `IMG_6938.jpeg` | **Draft below** | The implementation narrative lists expected host audit-event categories, not proof that all Windows/Linux guests forward events. |
| 20 | Database Audit Logging | Fully Implemented | p.7, `IMG_6938.jpeg` | **Draft below** | The narrative reports database logs forwarded to FNA Splunk for INTEG, UAT and Production, but coverage of detailed SQL events remains unclear. |
| 21 | Application Audit Logging | Fully Implemented | p.7, `IMG_6938.jpeg` | **Draft below** | The Application Audit Logging narrative describes SDLC controls and historical SAST limitations rather than the actual application logs. |
| 22 | Endpoint Security/AV | Partially Implemented | p.8, `IMG_6939.jpeg` | **Draft below** | The checklist references Tanium and antivirus for RH Linux/Windows STARS servers, without showing complete AVS guest coverage. |
| 23 | Storage Security | Fully Implemented | p.8, `IMG_6939.jpeg` | **Draft below** | The Storage Security narrative discusses audit monitoring, not the actual safeguards for data stored on AVS. |
| 24 | Database Security | Fully Implemented | p.8, `IMG_6939.jpeg` | **Draft below** | The Database Security narrative acknowledges some detailed SQL activity may not reach or be reviewed through Splunk. |
| 25 | Limiting Public Access | Fully Implemented | p.9, `IMG_6940.jpeg` | **Draft below** | The Limiting Public Access narrative describes audit reporting but does not identify active external STARS endpoints. |
| 26 | Web Application Scanning | Fully Implemented | p.9, `IMG_6940.jpeg` | **Draft below** | The Web Application Scanning description cites audit-record generation instead of an Invicti scan schedule and results. |
| 27 | Operating System Vulnerability Scanning | Fully Implemented | p.9, `IMG_6940.jpeg` | **Draft below** | The OS Vulnerability Scanning narrative does not substantiate authenticated scanning of the current FNA AVS guest inventory. |
| 28 | Container Scanning | Fully Implemented | p.9, `IMG_6940.jpeg` | **Draft below** | The Container Scanning narrative describes application audit events, without establishing whether STARS deploys containers. |
| 29 | Cloud Platform Security Scanning | Fully Implemented | p.10, `IMG_6941.jpeg` | **Draft below** | The Cloud Platform Security Scanning narrative discusses Splunk SOC monitoring rather than cloud/AVS baseline vulnerability assessment. |
| 30 | Static Application Security Testing | Fully Implemented | p.10, `IMG_6941.jpeg` | **Draft below** | The Static Application Security Testing implementation text describes backup/contingency planning, not SAST execution. |
| 31 | Code Repository | Fully Implemented | p.10, `IMG_6941.jpeg` | **Draft below** | The Code Repository implementation description contains contingency/backup content rather than repository security information. |
| 32 | Security Information Event Monitoring | Fully Implemented | p.11, `IMG_6942.jpeg` | **Draft below** | The Security Information Event Monitoring narrative describes IAL/AAL and ICAM, not SIEM detections or log source coverage. |
| 33 | DevSecOps Tools | Fully Implemented | p.11, `IMG_6942.jpeg` | **Draft below** | The DevSecOps implementation narrative focuses on application role-based authorization, not security tooling. |
| 34 | Multi-Factor Authentication | Partially Implemented | p.11, `IMG_6942.jpeg` | **Draft below** | MFA is described as an inherited EAD/FNS-GSS/ICAM control, but full coverage of STARS user populations is not demonstrated. |
| 35 | Password Policy | Fully Implemented | p.11, `IMG_6942.jpeg` | **Draft below** | The Access Control SOP describes inherited identity and password requirements; local service/SQL/Linux account coverage is unclear. |
| 36 | PII Storage and Protection | Fully Implemented | p.12, `IMG_6943.jpeg` | **Draft below** | The PII Storage and Protection implementation narrative discusses AD Group Policy password requirements rather than PII data safeguards. |
| 37 | Federated Identity | Partially Implemented | p.12, `IMG_6943.jpeg` | **Draft below** | The checklist refers to ICAM federation and organizational identities but does not fully map STARS authentication paths. |
| 38 | Device Posture-Based Access | Fully Implemented | p.12, `IMG_6943.jpeg` | **Draft below** | The Device Posture-Based Access narrative references account deactivation rather than device compliance at login. |
| 39 | Software Asset Inventory Automation and Reconciliation | Fully Implemented | p.12, `IMG_6943.jpeg` | **Draft below** | The software asset inventory description instead references RA-10/threat hunting. |
| 40 | Threat Hunting | Partially Implemented | p.12, `IMG_6943.jpeg` | **Draft below** | Earlier notes say STARS Legacy joined the Splunk Threat Hunting Program, but the current AVS-hosted scope is unclear. |
| 41 | SDLC Security Capabilities | Fully Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | The SDLC narrative names SonarQube, Invicti and Tenable, but the security gates for Legacy/3.0 releases are unclear. |
| 42 | Vulnerability Management | Fully Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | The Vulnerability Management narrative describes daily vulnerability-review and prioritization processes. |
| 43 | Attribute Visibility/Analytics | Partially Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | The Attribute Visibility/Analytics cell does not identify an implemented automated analytic mechanism. |
| 44 | Identity Risk Profile | Partially Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | The identity-risk profile control lacks a description of operational risk-based authorization. |
| 45 | Automated Access Revocation | Partially Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | Account termination is discussed elsewhere, but automatic revocation of STARS application roles and SQL accounts is not established. |
| 46 | Database Backup | Not Applicable | p.13, `IMG_6944.jpeg` | **Draft below** | The row is marked Not Applicable because STARS operates SQL Server on AVS, not as an Azure PaaS database. |
| 47 | Log Alerts for Policy Changes | Partially Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | The implementation cell does not show active alerts for network, security or identity policy changes. |
| 48 | Alert Email Address | Partially Implemented | p.13, `IMG_6944.jpeg` | **Draft below** | No validated STARS security-alert distribution address or delivery test is documented in the visible cell. |
| 49 | Diagnostic Logs are not enabled | Partially Implemented | p.14, `IMG_6945.jpeg` | **Draft below** | The diagnostic-logging requirement is specific to Azure App Service, but STARS currently runs on FNA AVS guests. |
| 50 | Other | Partially Implemented | p.14, `IMG_6945.jpeg` | **Draft below** | No distinct additional technology/security control is described in the Other row. |

## Paste-ready Initial Validation Results for the 36 empty cells

**Use selectively.** The original yellow reviewer entries for controls **2–15** remain intact. Each proposed entry uses the existing style: dated ISD observation, then Action Required and a request for the response in **Technical Party POC Updates, column K** (verify the live workbook still uses K). The tag **DRAFT** must be removed only when the reviewer approves the note and records the accurate validation date.

### 1. Complete Inventory

**Source:** PDF page 1, `IMG_6932.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The STARS implementation narrative describes applications and users rather than a current AVS system-component inventory.
>
> **Action Required:** FNA AVS Infrastructure/Application Team, Please provide the current hardware, guest VM, OS, software, SQL database, application and service inventories and reconcile them to the SSP and Configuration Management Plan.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 16. Least Privilege for IAM

**Source:** PDF page 6, `IMG_6937.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** STARS's Access Control SOP describes application-role least privilege, but active permissions and approval evidence have not been verified.
>
> **Action Required:** ICAM/STARS Application Team, Please confirm current application roles, privileged SQL/AVS assignments, last access review and exception approvals.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 17. SSO for Cloud Access (P Accounts)

**Source:** PDF page 6, `IMG_6937.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The implementation cell describes Tenable scanning rather than privileged cloud sign-in.
>
> **Action Required:** ICAM/FNA AVS Team, Please confirm P-account SSO and MFA enforcement for Azure/AVS administrative access and identify local or emergency account exceptions.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 18. Platform Audit Logging

**Source:** PDF page 6, `IMG_6937.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The narrative references centralized platform auditing without identifying all current FNA AVS event sources.
>
> **Action Required:** FNA AVS/ISD Splunk Team, Please identify vCenter, ESXi, NSX, vSAN and firewall syslogs and the collection/forwarding configuration for each.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 19. Host Audit Logging

**Source:** PDF page 7, `IMG_6938.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The implementation narrative lists expected host audit-event categories, not proof that all Windows/Linux guests forward events.
>
> **Action Required:** FNA AVS/ISD Splunk Team, Please identify in-scope STARS guest VMs, deployed audit collection agents, FNA Splunk sourcetypes and retention.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 20. Database Audit Logging

**Source:** PDF page 7, `IMG_6938.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The narrative reports database logs forwarded to FNA Splunk for INTEG, UAT and Production, but coverage of detailed SQL events remains unclear.
>
> **Action Required:** STARS DBA/ISD Splunk Team, Please identify SQL audit events ingested by Splunk and the database queries, access events or other activity retained only locally.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 21. Application Audit Logging

**Source:** PDF page 7, `IMG_6938.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Application Audit Logging narrative describes SDLC controls and historical SAST limitations rather than the actual application logs.
>
> **Action Required:** STARS Application/ISD Splunk Team, Please identify Tomcat/STARS application audit categories, Splunk ingestion, retention and any uncollected events.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 22. Endpoint Security/AV

**Source:** PDF page 8, `IMG_6939.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** The checklist references Tanium and antivirus for RH Linux/Windows STARS servers, without showing complete AVS guest coverage.
>
> **Action Required:** FNA AVS Endpoint Security Team, Please verify antivirus/EDR enrollment, centrally applied policies and current signatures across all in-scope FNA AVS guest servers.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 23. Storage Security

**Source:** PDF page 8, `IMG_6939.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Storage Security narrative discusses audit monitoring, not the actual safeguards for data stored on AVS.
>
> **Action Required:** FNA AVS Infrastructure/DBA Team, Please confirm vSAN encryption, SQL/file storage permissions and backup storage access/encryption protections.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 24. Database Security

**Source:** PDF page 8, `IMG_6939.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Database Security narrative acknowledges some detailed SQL activity may not reach or be reviewed through Splunk.
>
> **Action Required:** STARS DBA/ISD Team, Please identify affected SQL events and document the current database hardening, access restrictions, encryption, patching and monitoring controls.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 25. Limiting Public Access

**Source:** PDF page 9, `IMG_6940.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Limiting Public Access narrative describes audit reporting but does not identify active external STARS endpoints.
>
> **Action Required:** FNA AVS Network/Application Team, Please provide current externally accessible STARS, OSA and ORA endpoints, ingress controls and private/backend access restrictions.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 26. Web Application Scanning

**Source:** PDF page 9, `IMG_6940.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Web Application Scanning description cites audit-record generation instead of an Invicti scan schedule and results.
>
> **Action Required:** Application Security Team, Please provide the authorized Invicti web/API targets, scan frequency, authenticated coverage, latest results and remediation tracking.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 27. Operating System Vulnerability Scanning

**Source:** PDF page 9, `IMG_6940.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The OS Vulnerability Scanning narrative does not substantiate authenticated scanning of the current FNA AVS guest inventory.
>
> **Action Required:** FNA AVS Vulnerability Team, Please confirm Nessus/Tenable authenticated scan coverage, last completed scans, open findings and approved exceptions per guest.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 28. Container Scanning

**Source:** PDF page 9, `IMG_6940.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Container Scanning narrative describes application audit events, without establishing whether STARS deploys containers.
>
> **Action Required:** STARS Application/FNA AVS Team, Please confirm the STARS container inventory and scanner coverage; if no containers are deployed, provide an inventory-based Not Applicable rationale.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 29. Cloud Platform Security Scanning

**Source:** PDF page 10, `IMG_6941.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Cloud Platform Security Scanning narrative discusses Splunk SOC monitoring rather than cloud/AVS baseline vulnerability assessment.
>
> **Action Required:** FNA AVS Cloud Security Team, Please identify current AVS, NSX, guest and configuration-baseline scanning tools, recent results and exceptions.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 30. Static Application Security Testing

**Source:** PDF page 10, `IMG_6941.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Static Application Security Testing implementation text describes backup/contingency planning, not SAST execution.
>
> **Action Required:** AppSec/DevOps Team, Please provide current SonarQube scan reports, covered code repositories, pipeline triggers and enforcement for STARS Legacy and STARS 3.0.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 31. Code Repository

**Source:** PDF page 10, `IMG_6941.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Code Repository implementation description contains contingency/backup content rather than repository security information.
>
> **Action Required:** STARS Application/DevOps Team, Please confirm the authorized repositories, owners, user permissions, branch protections, secret scanning and production release links.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 32. Security Information Event Monitoring

**Source:** PDF page 11, `IMG_6942.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Security Information Event Monitoring narrative describes IAL/AAL and ICAM, not SIEM detections or log source coverage.
>
> **Action Required:** ISD Splunk Team, Please identify the STARS AVS, guest, SQL and application logs ingested into FNA Splunk, active alert rules, review owners and collection gaps.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 33. DevSecOps Tools

**Source:** PDF page 11, `IMG_6942.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The DevSecOps implementation narrative focuses on application role-based authorization, not security tooling.
>
> **Action Required:** Application Security/DevOps Team, Please identify the approved source control/CI/CD systems and integrated SAST, DAST, secret, dependency and release-policy checks.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 34. Multi-Factor Authentication

**Source:** PDF page 11, `IMG_6942.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** MFA is described as an inherited EAD/FNS-GSS/ICAM control, but full coverage of STARS user populations is not demonstrated.
>
> **Action Required:** ICAM/STARS Application Team, Please verify phishing-resistant MFA enforcement for internal, external, contractor and privileged users and document any temporary-password or local-account exceptions.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 35. Password Policy

**Source:** PDF page 11, `IMG_6942.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Access Control SOP describes inherited identity and password requirements; local service/SQL/Linux account coverage is unclear.
>
> **Action Required:** ICAM/FNA AVS/DBA Team, Please confirm applicable password policy, minimum controls, secret rotation and exceptions for identities not fully covered by ICAM.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 36. PII Storage and Protection

**Source:** PDF page 12, `IMG_6943.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The PII Storage and Protection implementation narrative discusses AD Group Policy password requirements rather than PII data safeguards.
>
> **Action Required:** STARS Privacy/Application/DBA Team, Please identify current PII databases, files and backups, plus encryption, restricted access, retention and data-handling controls.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 37. Federated Identity

**Source:** PDF page 12, `IMG_6943.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** The checklist refers to ICAM federation and organizational identities but does not fully map STARS authentication paths.
>
> **Action Required:** ICAM/STARS Application Team, Please confirm current eAuthentication/ICAM relying-party configuration, external identity path and any nonfederated users.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 38. Device Posture-Based Access

**Source:** PDF page 12, `IMG_6943.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Device Posture-Based Access narrative references account deactivation rather than device compliance at login.
>
> **Action Required:** ICAM/FNA AVS Team, Please confirm whether managed-device status, certificate compliance or endpoint risk is actually checked for STARS user and administrative access.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 39. Software Asset Inventory Automation and Reconciliation

**Source:** PDF page 12, `IMG_6943.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The software asset inventory description instead references RA-10/threat hunting.
>
> **Action Required:** FNA AVS Asset Management Team, Please identify the automated software/VM discovery tool, inventory coverage and reconciliation against approved STARS software baselines.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 40. Threat Hunting

**Source:** PDF page 12, `IMG_6943.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** Earlier notes say STARS Legacy joined the Splunk Threat Hunting Program, but the current AVS-hosted scope is unclear.
>
> **Action Required:** ISD Threat Hunting Team, Please confirm STARS AVS telemetry is included in current hunts and provide current onboarding or hunt-evidence references.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 41. SDLC Security Capabilities

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The SDLC narrative names SonarQube, Invicti and Tenable, but the security gates for Legacy/3.0 releases are unclear.
>
> **Action Required:** STARS Application/DevOps Team, Please confirm current development/release environments, scanning triggers, mandatory security gates and exception approvals.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 42. Vulnerability Management

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Fully Implemented

> **2026-10-30 ISD DRAFT:** The Vulnerability Management narrative describes daily vulnerability-review and prioritization processes.
>
> **Action Required:** STARS Application/Vulnerability Team, Please provide a current finding tracker showing scope, owners, priority, remediation deadlines and accepted exceptions.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 43. Attribute Visibility/Analytics

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** The Attribute Visibility/Analytics cell does not identify an implemented automated analytic mechanism.
>
> **Action Required:** ISD Analytics/ICAM Team, Please identify any identity, device or workload attributes used in automated analytics for STARS and the corresponding detections.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 44. Identity Risk Profile

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** The identity-risk profile control lacks a description of operational risk-based authorization.
>
> **Action Required:** ICAM Team, Please identify identity assurance requirements separately from any automated sign-in/user risk scoring or dynamic access decisions.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 45. Automated Access Revocation

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** Account termination is discussed elsewhere, but automatic revocation of STARS application roles and SQL accounts is not established.
>
> **Action Required:** ICAM/STARS Application Team, Please demonstrate account termination/revocation across EAD/ICAM, STARS application roles and SQL/privileged credentials.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 46. Database Backup

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Not Applicable

> **2026-10-30 ISD DRAFT:** The row is marked Not Applicable because STARS operates SQL Server on AVS, not as an Azure PaaS database.
>
> **Action Required:** FNA AVS/SQL DBA/Continuity Team, Please confirm if Not Applicable applies only to the PaaS-specific backup requirement. Separately provide SQL Server backup retention, frequency, off-site protection and restore-test evidence under applicable contingency controls.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 47. Log Alerts for Policy Changes

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** The implementation cell does not show active alerts for network, security or identity policy changes.
>
> **Action Required:** FNA AVS/ISD Splunk Team, Please identify alerts and recipients for AVS NSX/firewall, critical configuration or privilege changes and provide a recent test.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 48. Alert Email Address

**Source:** PDF page 13, `IMG_6944.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** No validated STARS security-alert distribution address or delivery test is documented in the visible cell.
>
> **Action Required:** ISD Splunk/STARS Application Team, Please identify current STARS alert mailbox/distribution recipients, owners and evidence that notifications are delivered.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 49. Diagnostic Logs are not enabled

**Source:** PDF page 14, `IMG_6945.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** The diagnostic-logging requirement is specific to Azure App Service, but STARS currently runs on FNA AVS guests.
>
> **Action Required:** FNA AVS/ISD Splunk Team, Please confirm whether any App Service resource is in scope. Separately document enabled VMware syslogs and guest, SQL and application diagnostic feeds.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

### 50. Other

**Source:** PDF page 14, `IMG_6945.jpeg` | **Recorded status:** Partially Implemented

> **2026-10-30 ISD DRAFT:** No distinct additional technology/security control is described in the Other row.
>
> **Action Required:** STARS Application/ISD Team, Please confirm any additional STARS technology or outstanding security exceptions; otherwise indicate no additional items apply.
>
> Please provide a response in Technical Party POC Updates, column K.

**Internal-first validation:** Check the corresponding AVS/ICAM/Splunk/SQL/app security evidence before forwarding the question. If ISD already has sufficient verification, document the observation instead of issuing a redundant request.

## Already-completed Initial Validation Results: preserve

These are **summaries of the existing reviewer notes**, not replacement text. The notes remain in the current checklist unless the reviewer agrees to revise them.

| # | Control | PDF page | Already documented |
|---|---|---:|---|
| 2 | Network Architecture | 1 | Network Architecture Diagram review request for current AVS topology. |
| 3 | Auditable Events Form | 1 | Auditable Events Form completed in 2023; reviewer requests application-team updates. |
| 4 | Data Flow Diagrams | 2 | Current Data Flow Diagram from Additional Evidence requested. |
| 5 | Network Segmentation | 2 | Old DISC network wording requires updated FNA AVS location and segmentation details. |
| 6 | Use of GFE for Application Development | 2 | Confirmation requested that GFE is used for STARS development/maintenance. |
| 7 | Change Control Board | 3 | Reviewer references approved change request and recommends Fully Implemented. |
| 8 | Encryption in Transit | 3 | Reviewer seeks confirmation of TLS 1.2/1.3 implementation and any update timeline. |
| 9 | Encryption at Rest | 3 | Reviewer seeks timeline for remaining data-at-rest encryption. |
| 10 | PKI Management | 4 | Reviewer asks whether STARS PII is protected with customer-managed keys. |
| 11 | VM/Server Hardening | 4 | Reviewer documents five STARS VMs onboarded to Nessus; check current asset scope. |
| 12 | Cloud Platform Hardening | 4 | Reviewer requests CIS/ASC baseline confirmation for STARS on FNA AVS. |
| 13 | Cloud Service Offerings | 5 | Reviewer asks whether any non-Azure cloud services are in scope. |
| 14 | Firewall/IDS/IPS | 5 | Reviewer asks for current AVS firewall/IDS controls and a new network architecture diagram. |
| 15 | Web Application Firewall | 6 | Reviewer notes Cisco ASA perimeter firewalls but cannot confirm a true WAF covering STARS/OSA/ORA. |

## High-priority discussion points

| Focus | Controls | What the owner must establish |
|---|---|---|
| AVS placement and perimeter | 2, 5, 14, 15, 25 | Actual STARS/OSA/ORA internet routes, network segmentation, NSX/firewall protection, WAF policy or exceptions |
| Crypto and recovery | 8–10, 23–24, 36, 46 | vSAN vs SQL/PII encryption, backup retention, recoverability and transport security |
| Security logging and SIEM | 18–21, 29, 32, 49 | What VMware, server, SQL and application events are actually forwarded to and monitored by Splunk |
| IAM, MFA and lifecycle | 16–17, 34–35, 37–38, 45 | ICAM federation, P accounts, MFA exceptions, device-posture checks and automated role revocation |
| Scanning and SDLC | 26–31, 33, 41–42 | Invicti, Tenable, SonarQube, repositories, scans, release gates and remediations |
| Coverage, analytics and exceptions | 1, 22, 27–28, 39–40, 43–44, 47–48, 50 | Asset inventories, tools, hunting, risk analytics and alert ownership |

## Read-only discovery considerations

If STARS's AVS subscription is visible in Azure, a Resource Graph query can find certain AVS and shared Azure network resources:

```kusto
Resources
| where type in~ (
    "microsoft.avs/privateclouds",
    "microsoft.hybridcompute/machines",
    "microsoft.network/applicationgateways",
    "microsoft.network/applicationgatewaywebapplicationfirewallpolicies",
    "microsoft.cdn/profiles"
)
| project name, type, subscriptionId, resourceGroup, location
| order by type asc, name asc
```

**Important:** A missing resource in Azure Resource Graph does not prove a WAF, STARS VM or other safeguard is absent. Guest VMware inventory and NSX/firewall routing may need FNA AVS vCenter/NSX and security-network team evidence, and a shared WAF could reside outside the application subscription.

## Research and technical evidence used

- **AVS operating model:** Microsoft describes the guest OS/application/security responsibilities separately from the managed VMware infrastructure. [Microsoft AVS security governance](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/azure-vmware-solution/governance-security).
- **WAF suitability:** Microsoft recommends an OWASP-capable Azure Application Gateway WAF for HTTP(S) applications running on AVS guests. Packet-level network firewalls do not automatically prove application-layer WAF protection. [Microsoft AVS networking security](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/azure-vmware/eslz-security-governance-and-compliance).
- **Encryption:** Microsoft confirms AVS vSAN datastore encryption by default; SQL Server TDE uses separate encryption keys/certificates and requires its own review. [AVS storage](https://learn.microsoft.com/en-us/azure/azure-vmware/architecture-storage); [SQL Server TDE](https://learn.microsoft.com/en-us/sql/relational-databases/security/encryption/transparent-data-encryption?view=sql-server-ver16).
- **Monitoring:** Microsoft AVS syslog diagnostic settings can stream vCenter, ESXi, NSX, vSAN and VMware firewall logs, separate from guest/database/application events. [AVS syslog guidance](https://learn.microsoft.com/en-us/azure/azure-vmware/configure-vmware-syslogs).
- **SQL backups:** SQL Server running inside an AVS guest still needs a backup/recovery plan. The checklist's specific *PaaS geo-redundant database backup* requirement might be Not Applicable, but that does not make SQL Server backup control itself inapplicable. [Microsoft SQL continuity and recovery](https://learn.microsoft.com/en-us/sql/database-engine/sql-server-business-continuity-dr).
- **Control intent:** Verify the specific NIST SP 800-53 Rev. 5 objective for each row, not a pasted narrative about another control. [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final).

## Screenshot source index

| Page | Source image | Controls visible |
|---|---|---|
| 1 | `IMG_6932.jpeg` | 1. Complete Inventory; 2. Network Architecture; 3. Auditable Events Form |
| 2 | `IMG_6933.jpeg` | 4. Data Flow Diagrams; 5. Network Segmentation; 6. Use of GFE for Application Development |
| 3 | `IMG_6934.jpeg` | 7. Change Control Board; 8. Encryption in Transit; 9. Encryption at Rest |
| 4 | `IMG_6935.jpeg` | 10. PKI Management; 11. VM/Server Hardening; 12. Cloud Platform Hardening |
| 5 | `IMG_6936.jpeg` | 13. Cloud Service Offerings; 14. Firewall/IDS/IPS |
| 6 | `IMG_6937.jpeg` | 15. Web Application Firewall; 16. Least Privilege for IAM; 17. SSO for Cloud Access (P Accounts); 18. Platform Audit Logging |
| 7 | `IMG_6938.jpeg` | 19. Host Audit Logging; 20. Database Audit Logging; 21. Application Audit Logging |
| 8 | `IMG_6939.jpeg` | 22. Endpoint Security/AV; 23. Storage Security; 24. Database Security |
| 9 | `IMG_6940.jpeg` | 25. Limiting Public Access; 26. Web Application Scanning; 27. Operating System Vulnerability Scanning; 28. Container Scanning |
| 10 | `IMG_6941.jpeg` | 29. Cloud Platform Security Scanning; 30. Static Application Security Testing; 31. Code Repository |
| 11 | `IMG_6942.jpeg` | 32. Security Information Event Monitoring; 33. DevSecOps Tools; 34. Multi-Factor Authentication; 35. Password Policy |
| 12 | `IMG_6943.jpeg` | 36. PII Storage and Protection; 37. Federated Identity; 38. Device Posture-Based Access; 39. Software Asset Inventory Automation and Reconciliation; 40. Threat Hunting |
| 13 | `IMG_6944.jpeg` | 41. SDLC Security Capabilities; 42. Vulnerability Management; 43. Attribute Visibility/Analytics; 44. Identity Risk Profile; 45. Automated Access Revocation; 46. Database Backup; 47. Log Alerts for Policy Changes; 48. Alert Email Address |
| 14 | `IMG_6945.jpeg` | 49. Diagnostic Logs are not enabled; 50. Other |

## Evidence boundaries

These files are photos of a 14-page PDF print preview. They do not replace the native checklist, the Additional Evidence tab, current Azure/AVS configuration, or application-team attestations. Small-text source descriptions are paraphrased rather than presented as certain verbatim quotations. The underlying status cells and owner responses must be checked before the assessor signs off.
