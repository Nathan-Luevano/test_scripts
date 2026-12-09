# RFS Release 41.1: SIA Review

**CR:** CR202610201522  
**Planned deployment:** October 29, 2026  
**Source:** RFS 41.1 release notes, change request, and security scanning screenshots reviewed October 28, 2026.

> **Draft wording for the SIA.** Use the current, scoped scanner dashboards as the report of record and verify remediation or deployment status before presenting either as complete.

## Proposed Change Summary

RFS 41.1 application, access control, and framework updates.

## ISD Recommendation

**Conditionally Approve**

The release modifies security-sensitive access and upload functions, while existing scanner findings and an imminent Angular support deadline require follow-up.

## ISD Analysis: Potential Cybersecurity/Privacy Issues and Challenges

ISD has identified potential security impacts associated with changes to user role management, account deactivation, and document upload functionality. There are outstanding vulnerabilities identified by the following vulnerability scanning tools: Tenable Nessus and SonarQube.

## ISD Security Observations

- **Framework Upgrades:** RFS 41.1 upgrades Angular to 20.3.27 or newer and Node.js to 22.23.2. Angular 20 approaches end of support on November 28, 2026; a subsequent upgrade to a supported major version should be planned.
- **User Access Management:** New user-role creation, removal of Staff_User and Supervisor_User roles, and automatic deactivation following 60 days of inactivity require validation of authorized access and least privilege.
- **Document Uploads:** The ability to upload documents outside the Store Visit folder should preserve folder-level authorization, file-type/size validation, and applicable malware-scanning controls.
- **Application Changes:** Connection-pool and search updates should be tested for unintended availability, performance, and functional impacts.

Retain standard firewall-rule observations from the SIA template when applicable.

## Security Tool Vulnerability Summary

| Tool | Findings | Important qualification |
|---|---|---|
| Tenable Nessus | **25:** 5 Critical, 18 High, 2 Medium | **12 outside** and 13 within permitted remediation timeframes according to the reviewed screenshot. |
| Invicti | **0** | No findings in the reported ALF-RFS web application scan; this is not proof of zero risk. |
| SonarQube | **5 Low vulnerabilities; 1 High security hotspot** | The hotspot relates to disabled CSRF protection and requires technical review, not automatic classification as an exploitable vulnerability. |
| Microsoft Defender for Cloud | **Not verified for RFS in the material reviewed** | Do not report zero or borrow findings from another application. |

**Nessus follow-up:** The overdue group includes a Critical Windows Server 2022/Azure Stack HCI October 2026 update marked as KEV with an October 16 due date in the SIA screenshot, along with other outstanding software and configuration findings. Confirm the relevant CVE, asset owner, remediation status, and exception status; scanner findings should not be presented as already resolved.

**SonarQube follow-up:** Five Low findings concern logging of user-controlled data; the separate High security hotspot concerns the review of disabled Spring Security CSRF protection. CSRF can be legitimately disabled in certain stateless, non-cookie-authenticated APIs, but that reasoning must be verified and documented for this application.

## Detailed ISD Recommendation with Conditions

ISD recommends conditional approval with the following conditions:

1. The application team must coordinate with the appropriate resource owners to prioritize and track remediation of outstanding Nessus vulnerabilities, particularly overdue Critical and High findings, in accordance with USDA DR 3530-006.
2. The application team must review and address the SonarQube vulnerabilities and security hotspot, including the disabled CSRF-protection finding, and document the dispositions.
3. The application team must validate appropriate access controls for user-role changes, account deactivation, and expanded document-upload functionality prior to production deployment.
4. The application team must plan an upgrade to a supported Angular version before Angular 20 reaches end of support on November 28, 2026.

If the SIA template separately prescribes remediation targets, retain the departmentally approved timeframes without duplicating the same condition.

## Suggested Impacted NIST SP 800-53 Controls

- **RA-5:** Vulnerability Monitoring and Scanning
- **AC-2:** Account Management
- **AC-3:** Access Enforcement
- **SI-2:** Flaw Remediation

## Review Items / Open Questions

- **Release date inconsistency:** The notes describe an October 29 deployment, but the release-history table also references October 20 and the operational section references September 10. Confirm the authoritative production schedule.
- **Framework lifecycle:** Confirm the exact Angular and Node.js versions installed at deployment and the next supported-version upgrade plan.
- **Access-control testing:** Verify unauthorized users cannot create privileged roles, retain removed privileges, bypass inactivity deactivation, or upload/read files in unauthorized folders.
- **Critical findings:** Request current owner-specific Nessus remediation status, especially the KEV-marked overdue patch.
- **Scope:** Confirm the SonarQube project and latest scan correspond to ALF-RFS, and verify any RFS-specific Defender findings before adding them.

**Core rationale:** This is an application enhancement release with security-sensitive access and file-handling changes. Conditional approval recognizes the changes can proceed through review while retaining specific validation and vulnerability-remediation obligations.
