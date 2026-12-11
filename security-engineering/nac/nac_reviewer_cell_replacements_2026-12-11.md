# NAC Security Engineering Checklist: Full Reviewer-Feedback Cell Replacements

**Updated:** 2026-12-11  
**Purpose:** Restore and preserve the technical detail in the 12 controls Mike reviewed, while using independent ISD observations and clear, environment-specific application requests.

**Scope and preservation:** The NAC Security Requirements worksheet contains 50 controls. This document provides complete replacement wording for **both NAC PROD and NAC Pre-Prod for each of the 12 controls explicitly raised in Mike's feedback** (24 Initial Validation cells). The other 38 controls, any established application-team implementation descriptions and existing Technical Party POC Updates are **not rewritten or discarded**. Preserve earlier accurate ISD observations and source evidence unless Mike expressly requested their removal or new evidence demonstrates they are incorrect. The separate 50-control review remains the reference for all other rows.

**Paste mapping:** NAC PROD observation is in **column L** and NAC PROD application response is **column N**. NAC Pre-Prod observation is in **column M** and NAC Pre-Prod application response is **column O**. Row numbers are based on the previously reviewed workbook; verify that row positions have not shifted. Copy each `ISD:` statement and, **only where needed**, its separately provided `Action Required:` text into the same Initial Validation cell. Do not paste status guidance or ISD internal follow-up.

**Evidence limits:** The two Azure Resource Graph exports available to this review both appeared to be **Pre-Prod** scoped. Those exports support the specific Pre-Prod observations noted below but cannot substantiate detailed NAC PROD resource settings. The NAC PROD entries retain independently known architecture, reviewer-confirmed details, reported application behavior and Microsoft service behavior without inventing PROD scan results. In particular, the exports do not prove WAF policy association for every endpoint, private endpoint approval or use, actual negotiated TLS versions, or exact App Service/SCM minimum TLS settings.

**Writing rule:** ISD entries are declarative statements of observed configuration, established architecture or clearly attributed team statements. No self-citation of the checklist, vague `pending validation` phrasing or questions in the ISD paragraph. Preserve useful factual detail rather than artificially compressing the assessment. Requests are isolated under Action Required; internal verifications are in reviewer-only notes.

---

## 8. Encryption in Transit (Excel row 9)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD uses Azure-hosted web applications and function services with HTTPS as the intended transport. The application architecture identifies TLS 1.2 as its minimum supported protocol, which does not disable TLS 1.3 on compatible Azure endpoints. Azure App Service supports TLS 1.2 and 1.3, with minimum inbound TLS configured separately for application and deployment (SCM) endpoints. A minimum TLS setting demonstrates the protocol floor, not the TLS version negotiated by every client connection.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod Azure configuration results identify a minimum TLS version of 1.2 on the reviewed Storage Accounts, Cosmos DB accounts and Event Hubs. HTTPS-only is enabled for the reviewed App Services and deployment slots, and APIM frontend/backend settings disable TLS 1.0 and TLS 1.1. A minimum TLS version of 1.2 allows TLS 1.2 and TLS 1.3 where the Azure service and client support them; the reviewed settings do not indicate that TLS 1.3 has been disabled. Separate App Service and SCM minimum inbound TLS settings were not established by this export.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** Keep the existing Fully Implemented assessment provisionally. Mike requested correction of the TLS 1.3 interpretation, not deletion of the TLS configuration details.

**ISD internal follow-up (not worksheet text):** Verify independent NAC PROD configuration evidence and inspect App Service/Function minimum inbound TLS and separate SCM/deployment-site TLS settings. The Pre-Prod Azure Resource Graph export supports the identified resource settings, but it does not prove the TLS version negotiated on a particular connection. No application-team question is needed solely because the minimum is TLS 1.2.

---

## 14. Firewall/IDS/IPS (Excel row 15)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD uses Azure API Management (APIM), network access-control measures and WAF capabilities as parts of its application boundary protection. WAF protection is not implemented in front of every APIM instance. That architecture was previously discussed with ISD in relation to the cost of APIM WAF deployment and other protective measures. APIM access controls, network security rules and a WAF provide different forms of protection; their presence does not, on its own, verify a dedicated network intrusion-detection or intrusion-prevention service.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod Azure resources include APIM, Network Security Groups, Application Gateways and WAF policies. These resources support API access controls, network-layer restrictions and web application request inspection, respectively. The established NAC architecture excludes certain APIM instances from WAF coverage, an exception previously discussed with ISD in the context of cost and available alternative protections. Resource inventory establishes that these components exist but does not independently establish the traffic path, policy association or dedicated IDS/IPS coverage for every service.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** Change to Partially Implemented as Mike recommended, while retaining the historical APIM/WAF exception and boundary protection details. Do not imply a separate IDS or IPS has been verified.

**ISD internal follow-up (not worksheet text):** Locate the prior ISD APIM/WAF discussion and original validation; review effective NSG/ACL, Application Gateway and WAF boundary routing, and distinguish these from dedicated intrusion-detection/prevention tooling.

---

## 15. Web Application Firewall (WAF) (Excel row 16)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD web applications and APIs are externally facing and support authorized state-agency users. NAC uses WAF protections for portions of its public application boundary; however, the architecture does not place every APIM instance behind a WAF. The exception has already been discussed with ISD in relation to cost and other security measures. Effective WAF protection depends on a policy being attached to the entry point that actually handles incoming traffic and on its active enforcement mode.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod web applications and APIs are also externally facing for state-agency use. The Azure configuration review identified Azure Front Door and Application Gateway WAF policies, including policies enabled in Prevention mode. The application architecture still has a known APIM WAF coverage exception. Because WAF policies can be associated with particular sites, listeners or routes, the presence of an enabled Prevention policy does not independently demonstrate that every public NAC endpoint is protected.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** Use Partially Implemented provisionally. Mike established that NAC is externally facing and asked to remove the question asking whether it is internal.

**ISD internal follow-up (not worksheet text):** Independently map public web/API endpoints to Front Door and Application Gateway WAF policy associations. Check policy enabled state, Detection versus Prevention mode, and exceptions for APIM. A policy in a subscription does not mean each endpoint is covered.

---

## 16. Least Privilege for IAM (Excel row 17)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD is hosted on Azure resources where management-plane permissions can be assigned through Azure role-based access control (RBAC) at the subscription, resource-group or individual-resource level. NAC also has application-level access controls that are assessed under the relevant access-control requirements. Least privilege depends on the specific role definitions, assigned identities and resource scopes, not simply on the presence of Azure authentication or single sign-on. The available Pre-Prod resource export is not evidence of the specific permissions assigned in NAC PROD.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod Azure Resource Graph results identify RBAC role assignments at subscription, resource-group and individual-resource scopes. These scopes provide different levels of management access, so a broad subscription-level assignment may affect more resources than a narrowly scoped assignment. The reviewed query output did not resolve most role names or effective permissions. Consequently, the role-assignment inventory demonstrates that access assignments exist but does not by itself establish that each assignment is restricted to the minimum privileges required.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** Retain the existing status while ISD evaluates role assignments. Mike requested more precise review of actual access, not an automatic app-team question.

**ISD internal follow-up (not worksheet text):** Review NAC PROD and NAC Pre-Prod in Azure Portal > Access control (IAM) > Role assignments. Resolve role definitions, principals, scopes, broad Owner/Contributor assignments and privileged identities. Seek app-owner justification only for permissions that ISD cannot assess independently.

---

## 23. Storage Security (Excel row 24)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD uses Azure Storage Accounts as supporting application resources. Azure Storage security has separate controls for secure HTTPS transfer, allowed network paths, private endpoint connectivity, encryption at rest and anonymous blob access. An account may prohibit anonymous blob access while still retaining a publicly addressable service endpoint subject to authentication and network restrictions. The reviewed Azure export was Pre-Prod scoped, so the specific NAC PROD network default actions and private endpoint states are not established by that export.
```

**NAC PROD | Action Required, response column N**

```text
Action Required: Application Team, please explain the architectural, operational or cost-related need for any NAC PROD Storage Accounts that permit public network access and identify the intended network restrictions or alternative protections for those accounts.
Please provide a response in Technical Party POC Updates, column N.
```

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod Azure Storage Account configuration results show secure transfer enforcement, disabled anonymous blob access and private endpoint connection records. Most of the reviewed accounts apply network access restrictions, while some have a default network action of Allow. These findings distinguish encrypted transport and anonymous-access prevention from network reachability: a private endpoint record does not alone prove that public access is disabled or that the endpoint connection is approved and being used.
```

**NAC Pre-Prod | Action Required, response column O**

```text
Action Required: Application Team, please explain why the identified NAC Pre-Prod Storage Accounts with network rules allowing public access or a default action of Allow require those settings, including relevant architectural, operational or cost considerations and any additional safeguards.
Please provide a response in Technical Party POC Updates, column O.
```

**Reviewer-only status guidance:** Retain existing status until the network configuration and architecture rationale are reconciled. Preserve the secure transfer, anonymous blob access, private endpoint and default-rule findings.

**ISD internal follow-up (not worksheet text):** Verify actual NAC PROD Storage Account configuration independently. For Pre-Prod, examine accounts with a default network action of Allow and check publicNetworkAccess, firewall exceptions, private endpoint connection approval and use. Do not equate public network access with anonymous blob access.

---

## 24. Database Security (Excel row 25)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD includes Azure-hosted database services as part of its supporting application architecture. Azure Cosmos DB supports private endpoints, IP filtering and virtual-network access rules, which are distinct from the setting that enables or disables its public service endpoint. Database security additionally involves authenticated access, transport encryption, monitoring and the security of stored data. The available Pre-Prod configuration results do not establish the actual public-network settings, private-endpoint state or access restrictions of each NAC PROD database.
```

**NAC PROD | Action Required, response column N**

```text
Action Required: Application Team, please explain whether any NAC PROD Cosmos DB or other supporting database endpoints must remain publicly accessible and, if so, the architectural or operational justification and the restrictions protecting access.
Please provide a response in Technical Party POC Updates, column N.
```

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod Cosmos DB configuration results show a minimum TLS version of 1.2, configured IP and virtual-network access restrictions, and private endpoint connection records. Public network access is enabled for the reviewed Cosmos DB accounts. That setting allows a public network path to exist subject to applicable firewall rules and authentication; it does not, by itself, establish unrestricted or anonymous database access. The private endpoint connection records do not independently establish connection approval or active use, and separate Azure SQL settings were not covered by these Cosmos DB results.
```

**NAC Pre-Prod | Action Required, response column O**

```text
Action Required: Application Team, please explain the architectural, operational or cost-related reason that NAC Pre-Prod Cosmos DB public network access remains enabled despite the available private endpoint connections and network restrictions.
Please provide a response in Technical Party POC Updates, column O.
```

**Reviewer-only status guidance:** Retain existing status while checking network configuration and exception rationale; do not repeat a broad 'fully implemented' claim as an independent validation.

**ISD internal follow-up (not worksheet text):** The reviewed Pre-Prod export provides Cosmos DB networking settings, not complete Azure SQL configuration. Independently review NAC PROD and Pre-Prod database firewall, private endpoint approval, access/authentication controls, Defender/assessment findings and audit settings.

---

## 25. Limiting Public Access (Excel row 26)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD web applications and APIs are intentionally externally facing to serve authorized state agencies. Public access to those intended application/API entry points is consistent with the system's function and does not mean that every resource in the Azure subscription should be directly accessible from the internet. Azure APIM, gateway/WAF protections, virtual networks, resource firewalls and private endpoints can constrain traffic to supporting services. Public application ingress and the public-network configuration of databases, Storage Accounts and other back-end services therefore require separate consideration.
```

**NAC PROD | Action Required, response column N**

```text
Action Required: Application Team, please identify any NAC PROD supporting resources, other than the intended public web/API entry points, that must retain public network access and provide the architectural or operational justification for those exceptions.
Please provide a response in Technical Party POC Updates, column N.
```

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod web applications and APIs are intentionally externally facing to support testing and integration with authorized state agencies. Azure configuration results identify public-network settings on some supporting services as well as private endpoint connection records and network restrictions. Public-network access enabled on a resource is not equivalent to anonymous access, and the existence of a private endpoint does not automatically disable its public endpoint. The reviewed resource configuration therefore supports distinguishing intended public application access from direct network exposure of backend services.
```

**NAC Pre-Prod | Action Required, response column O**

```text
Action Required: Application Team, please identify any NAC Pre-Prod supporting services that require public network access beyond the intended public web/API entry points and explain the reason for retaining that access and the applicable restrictions.
Please provide a response in Technical Party POC Updates, column O.
```

**Reviewer-only status guidance:** Retain existing status pending the application architecture rationale. Mike confirmed that the NAC website and APIs are externally facing for state-agency use, so remove any question about whether the application is internal.

**ISD internal follow-up (not worksheet text):** Verify public application entry points, gateway/APIM routes, supporting resource public-network settings and private endpoint restrictions separately for NAC PROD and Pre-Prod. Public-facing web/API functionality does not justify unrestricted exposure of backend databases or Storage Accounts.

---

## 31. Code Repository (Excel row 32)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC uses FNA GitHub for source code repository management supporting application development and releases, including changes ultimately deployed to NAC PROD. A central repository provides a location for versioned application code and change history. Source code hosting is distinct from the security of access permissions, branch protections, required reviews and automated scanning, which require their own configuration evidence; repository use alone does not establish that each of these safeguards is active.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC uses FNA GitHub for source code repository management supporting application development and releases, including changes tested or deployed in NAC Pre-Prod. The repository supports version control and traceability of application changes, but repository hosting is separate from confirming who can approve changes, merge into protected branches or run security checks. The reviewer identified FNA GitHub as the platform, with repository-specific details to be checked internally with the AppSec contacts.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** No new application-team question at this stage. Mike identified FNA GitHub as the NAC repository platform and directed internal confirmation with Dom or JP.

**ISD internal follow-up (not worksheet text):** Check with Dom or JP for the actual NAC repository and owner before closing. If accessible, inspect branch protections, authorized access and code review controls internally; do not invent these controls in the ISD observation.

---

## 33. DevSecOps Tools (Excel row 34)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC uses FNA GitHub to manage application source code supporting NAC PROD. Repository hosting establishes version control, but it is not equivalent to security testing or enforced checks in the build and deployment process. Static analysis, dynamic application testing, dependency and secret scanning, infrastructure-as-code checks and release approval gates are separate DevSecOps capabilities. The reviewed evidence does not establish which additional tools, if any, are connected to the NAC PROD delivery pipeline or required before deployment.
```

**NAC PROD | Action Required, response column N**

```text
Action Required: Application Team, please identify the DevSecOps tools used in addition to FNA GitHub for NAC PROD and indicate which security scans or approval checks are enforced in its build and deployment process.
Please provide a response in Technical Party POC Updates, column N.
```

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC uses FNA GitHub for the source code that supports NAC Pre-Prod development, testing and deployment. Source code management does not alone demonstrate integration of SonarQube, Invicti, software composition analysis, secret scanning or infrastructure security checks. Those activities may be configured as distinct automated tools or manual review processes. The reviewed repository and Azure configuration evidence does not establish which additional security tools or release gates are operating specifically for NAC Pre-Prod.
```

**NAC Pre-Prod | Action Required, response column O**

```text
Action Required: Application Team, please identify the DevSecOps tools used in addition to FNA GitHub for NAC Pre-Prod and indicate which security scans or approval checks run before changes are promoted to higher environments.
Please provide a response in Technical Party POC Updates, column O.
```

**Reviewer-only status guidance:** Application-team input is needed about tools beyond GitHub; do not assume scanning tools are integrated just because the code is hosted in GitHub.

**ISD internal follow-up (not worksheet text):** After Dom or JP confirms the GitHub setup, send the question below. One response may cover both environments when the team confirms that the same pipelines and tools support NAC PROD and Pre-Prod.

---

## 36. PII Storage and Protection (if applicable) (Excel row 37)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: The NAC application team reports that PII within the NAC Azure environment is protected and encrypted. NAC PROD uses Azure-hosted application and data services where protection of PII spans transport encryption, storage encryption, authorized access and application data handling. TLS 1.2 as a minimum permitted transport version does not prevent a compatible Azure endpoint from negotiating TLS 1.3. Transport encryption protects data while it is transmitted, but does not by itself demonstrate encryption at rest, appropriate data access controls or complete PII safeguards.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: The NAC application team reports that PII within its Azure environment is protected and encrypted. NAC Pre-Prod configuration results identify minimum TLS 1.2 settings on reviewed Storage Accounts, Cosmos DB and Event Hubs, plus HTTPS-only on reviewed App Services and slots. These are specific measures supporting encryption in transit, and TLS 1.3 may also be negotiated where compatible. The transport settings should be distinguished from encryption at rest, data classification, access restrictions and protections for any sensitive information used in testing.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** Preserve the existing team-reported PII encryption assertion and any prior non-TLS PII assessment. Mike's feedback concerned interpreting the TLS 1.2 minimum, not removing the data-protection context.

**ISD internal follow-up (not worksheet text):** Carry forward any independently established PII classifications, storage and encryption-at-rest evidence from the underlying checklist. Recheck NAC PROD evidence separately if making a configuration attestation. Do not infer full PII protection from TLS configuration alone; no new TLS 1.3 question is needed.

---

## 48. Alert Email Address (Excel row 49)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC PROD is integrated with Splunk for security log monitoring and alerting. The alert email recipient or distribution group is a separate operational setting from forwarding logs to Splunk; it determines where triggered notifications are delivered. The reviewed NAC Azure Resource Graph configuration does not establish the actual NAC PROD Splunk alert recipient, so no specific mailbox is attributed without independent alerting evidence.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC Pre-Prod uses Splunk for security event monitoring in the established NAC monitoring design. The alert recipient or distribution list determines who receives notifications and is separate from whether logs are collected or analyzed. The reviewed Azure resource inventory does not identify the actual NAC Pre-Prod Splunk notification mailbox; a recipient should be named only after inspection of the applicable Splunk alert configuration or confirmation from the ISD monitoring team.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Conditional follow-up only after ISD identifies actual alert recipients:**
- NAC PROD: Once Hunter or Celeste identifies the verified NAC PROD distribution list: Action Required: Application Team, please confirm that the [verified NAC PROD Splunk alert distribution address] remains the correct recipient for NAC PROD security alerts. Please provide a response in Technical Party POC Updates, column N.
- NAC Pre-Prod: Once Hunter or Celeste identifies the verified NAC Pre-Prod distribution list: Action Required: Application Team, please confirm that the [verified NAC Pre-Prod Splunk alert distribution address] remains the correct recipient for NAC Pre-Prod security alerts. Please provide a response in Technical Party POC Updates, column O.

**Reviewer-only status guidance:** No application-team request until ISD identifies the actual alert distribution list. Mike directed confirmation with Hunter or Celeste, followed by application-team confirmation of continued accuracy.

**ISD internal follow-up (not worksheet text):** Contact Hunter and Celeste to identify the actual NAC PROD and Pre-Prod Splunk alert email addresses/distribution lists. Check alert rule or delivery evidence internally. Once confirmed, include the real address in the appropriate dated observation and use the conditional Action Required text below.

---

## 50. Other: API Key Rotation (Excel row 51)

**NAC PROD | Initial Validation, column L**

```text
2026-12-11 ISD: NAC has proposed a two-year API key rotation interval for its integrations. The relevant interconnection security agreements (ISAs) define the agreed security requirements for exchanging information with partner systems, including any key rotation obligations. The proposal of a two-year interval does not, by itself, establish that existing NAC PROD keys are rotated on that interval or that every applicable ISA has been updated from any previous annual requirement.
```

**NAC PROD | Action Required, response column N**

**Not needed at this stage.** Do not add an Action Required sentence to the PROD cell.

**NAC Pre-Prod | Initial Validation, column M**

```text
2026-12-11 ISD: NAC has proposed a two-year API key rotation interval for its integrations, including where corresponding keys are used in NAC Pre-Prod. The applicable interconnection security agreements (ISAs) provide the formal schedule and obligations for the connected systems. Proposed operational timing and an agreed contractual or interconnection requirement are distinct; the reviewed materials do not independently establish that the two-year interval has been incorporated into every applicable ISA or implemented for each key.
```

**NAC Pre-Prod | Action Required, response column O**

**Not needed at this stage.** Do not add an Action Required sentence to the Pre-Prod cell.

**Reviewer-only status guidance:** No application-team request yet. Mike specifically directed consultation with Mike Chapman, NAC RMF POC, before asking the team to change or explain the ISA interval.

**ISD internal follow-up (not worksheet text):** Ask Mike Chapman whether applicable NAC ISAs specify annual rotation or a two-year interval. If they specify annual rotation, request the status and agreement-renewal timeline for aligning ISAs to the proposed two-year schedule. Do not claim the two-year interval is formally approved or currently enforced without confirmation.

---

## Source and evidence references (reviewer-only)

- Mike's NAC Security Engineering Checklist feedback of 2026-10-29, as supplied in conversation.
- Prior full control review: `nac_prod_preprod_checklist_review_2026-10-15.md` (includes original application responses and older draft questions).
- Earlier 2026-12-11 cell replacement revision, available in Git history, compared before re-expanding the entries.
- Azure Resource Graph Q1-Q8 screenshots/results previously reviewed. Both supplied results appeared Pre-Prod scoped; raw identifiable exports were not committed.
- [Microsoft Learn: Azure App Service minimum inbound and SCM TLS](https://learn.microsoft.com/en-us/azure/app-service/tls-minimum-version)
- [Microsoft Learn: Azure App Service TLS overview](https://learn.microsoft.com/en-us/azure/app-service/overview-tls)
- [Microsoft Learn: Azure Storage TLS minimum and TLS 1.3 support](https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-minimum-version)
- [Microsoft Learn: Azure Storage security and TLS minimum nuance](https://learn.microsoft.com/en-us/troubleshoot/azure/azure-storage/blobs/networking/storage-network-security-faq)
- [Microsoft Learn: Cosmos DB private endpoints and publicNetworkAccess](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints)
- [Microsoft Learn: Azure WAF policy scope and association](https://learn.microsoft.com/en-us/azure/networking/design-guide/web-application-firewall)
