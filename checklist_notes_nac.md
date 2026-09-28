Complete Inventory - Verify inventory reflects all current Azure resources and any newly added or decommissioned services.

Network Architecture - Confirm architecture diagrams reflect current VNets, subnets, endpoints, ports, and security components.

Auditable Events Form - Confirm auditable events documentation is current and includes any new services or functions.

Data Flow Diagrams - Verify data flow diagrams reflect current integrations and application data flows.

Encryption in Transit - Confirm all current endpoints enforce approved TLS and no insecure protocols remain enabled.

Encryption at Rest - Verify all current databases and storage resources remain encrypted and key configuration is unchanged.

VM/Server Hardening - Confirm NAC still has no VMs or other OS-managed compute that would make this applicable.

Cloud Platform Hardening - Review current Defender findings and confirm previously identified configuration deviations have been addressed or documented.

Firewall/IDS/IPS - Verify current firewall and WAF coverage, network rules, and any new externally accessible resources.

Web Application Firewall - Confirm all applicable web applications and APIs remain protected by WAF, including APIM if applicable.

Least Privilege for IAM Identity - Review current RBAC assignments, privileged roles, service principals, and stale access.

SSO for Cloud Access - Confirm SSO remains enforced and identify any accounts or services using alternate authentication.

Platform Audit Logging - Verify Azure platform and activity logs are still forwarded to Splunk and actively ingesting.

Host Audit Logging - Confirm no VM or host resources have been introduced since this was marked not applicable.

Database Audit Logging - Verify all current databases forward applicable audit logs to Splunk.

Application Audit Logging - Verify application and function logs are still forwarded to Splunk and new applications are included.

Endpoint Security/AV - Confirm no endpoint or VM resources now exist that would require endpoint protection.

Storage Security - Review current Defender storage findings and confirm public access and storage protections remain appropriately configured.

Database Security - Review current Defender database findings and confirm database security configurations remain compliant.

Limiting Public Access - Verify no new resources are publicly accessible and existing private endpoint and network restrictions remain in place.

Web Application Scanning - Confirm all current web applications and APIs are included in Invicti scanning and the scan schedule is current.

OS Vulnerability Scanning - Confirm no OS-managed resources have been added that would make this requirement applicable.

Container Scanning - Confirm no containers, registries, or containerized workloads have been introduced.

Cloud Platform Security Scanning - Review current Microsoft Defender for Cloud coverage and outstanding recommendations.

Static Application Security Testing - Confirm all current repositories are included in SonarQube or SAST scanning and scans are running as expected.

Security Information Event Monitoring - Verify all expected log sources are still feeding Splunk and security monitoring and alerting remain active.

Multi-Factor Authentication - Confirm MFA or PIV and applicable Conditional Access requirements remain enforced.

Password Policy - Confirm no local or password-based authentication has been introduced since this was marked not applicable.

PII Storage and Protection - Confirm PII scope has not changed and any new data elements remain appropriately protected.

Federated Identity - Verify federated or Entra authentication remains enforced and no unmanaged local identities exist.

Device Posture-Based Access - Reconfirm this remains not applicable based on the current access model.

Software Asset Inventory / Automation - Verify automated software and dependency inventory is current and unsupported or EOL components are identified.

Threat Hunting - Follow up on current status since this has been listed as Planned since 2022.

SDLC Security Capabilities - Verify SAST, DAST, and SCA tooling remains integrated with current repositories and CI/CD pipelines.

Attribute Visibility / Analytics - Confirm diagnostic logging and analytics remain enabled for current resources.

Identity Risk Profile - Confirm the existing identity assurance assessment remains accurate after any authentication changes.

Automated Access Revocation - Follow up on current status since this remains Partially Implemented and verify whether offboarding and deprovisioning are now automated.

Other - No update needed unless a new security requirement has been identified.

API Key Rotation / NAC-added Requirement - Verify the key rotation interval is still being followed and confirm the most recent rotation date.
