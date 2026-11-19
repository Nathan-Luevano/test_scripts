# NAC checklist scratchpad for final validation: Prod + Pre-Prod

> **Personal working notes, still rough.** This is what I would want next to the Excel worksheet to finish Final Validation, not a polished audit memo. Some sentences are final-cell angles, some are reminders to myself, and some are technical distinctions so we don't write a gap where a control is actually implemented.

**Updated:** November 19, 2026  
**Primary source:** newly shared 8-page **Scanned Documents(1).pdf**, which contains the NAC app team's implementation descriptions and ISD initial validation statements for Production and Pre-Production.  
**Older context:** [NAC reviewer feedback](https://github.com/Nathan-Luevano/test_scripts/blob/main/nac_security_checklist_reviewer_feedback_responses_2026-10-29.md) and [original 50-item NAC check](https://github.com/Nathan-Luevano/test_scripts/blob/main/security-engineering/nac/nac_prod_preprod_checklist_review_2026-10-15.md). The 8-page scan overrides older status assumptions where inconsistent.  
**Environment:** NAC is **Azure PaaS**, not FNA AVS. Separate implementation/initial/final validation by environment where evidence differs.  
**Where replies go:** Technical Party POC Updates **N=Prod, O=Pre-Prod** in this NAC checklist. Verify the actual Final Validation column letters in the workbook.  
**Honesty about work:** I have reviewed and compared the source material. I haven't newly logged into Azure, Splunk, Invicti, or Defender for these notes. "ISD verified" means that's what the source says ISD did. Don't present these as fresh live tests or accepted final statuses.

## Stuff I want her to look at FIRST

- **WAF / APIM:** We know NAC has Front Door/App Gateway WAF policies, but older APIM WAF exception and actual traffic routing have to be represented correctly. Mike said the business use is public access for authorized state agencies, not internal-only.
- **Storage / Cosmos / PII / CMK:** We have real resource counts and different public network restrictions, not "unknown everything." Public network reachability is different from anonymous blob exposure. PII key requirement is an applicability question.
- **Defender:** Oct. 19 source lists **35 Prod security configuration weaknesses (1 High, 4 Medium, 30 Low)** and **37 Pre-Prod (1 High, 5 Medium, 31 Low)**. Need remediation/approved exceptions to decide if any are actual overdue gaps.
- **TLS:** Azure minimum 1.2 can coexist with public TLS 1.3 negotiation. Do not copy an incorrect claim that 1.3 is unsupported.
- **2023 NAC Auditable Events Form:** parent item once, not a repeated gap in every logging/analytics row.
- **ISA and API key rotation:** proposed 2-year period versus currently signed annual language. Treat as a real policy-document discrepancy until properly amended.
- **Good quick closes:** existing CCB CR, P-account Entra SSO, no customer-managed VM/OS for scoped N/As, SonarQube/Invicti scans, Splunk integration.

**Mike's rule:** No second broad annual app-team question round. If N/O has no answer, mention the one-time response status in Final Validation, but do not invent a technical weakness. A real gap needs proof of something specifically missing.

**Security note:** These GitHub notes deliberately omit exact internal IP allowlists, resource IDs, user identity lists and scanner findings. Put those in approved internal Additional Evidence.

## Control-by-control scratch notes

### 1. Complete Inventory (p.1)

Both NAC environments are Azure PaaS and the application team says their inventories are in the Azure subscriptions and NAC SSP/CM Plan. The September 29 ISD action asks Infrastructure to review the Additional Evidence inventory in separate Prod/Pre-Prod responses. My actual point is not "no inventory"; it is whether the listed current resource counts and types match the SSP, especially 26 Prod vs 27 Pre-Prod Storage Accounts, 2 Cosmos DB accounts each, APIM, Front Door, gateway, Key Vault, Functions etc. For Final Validation I'd cite the existing inventory and record if the annual inventory update response is missing, but not call a missing response a security-control failure. Useful quick task: compare the dated list to the source inventory and link the approved export once.

---

### 2. Network Architecture (p.1)

There is a diagram in the SSP and the architecture, protocols, SLA, ISA, CM Plan and ICD are referenced. ISD asked for updated diagrams on September 29. So don't say "diagram missing." Need to see whether the existing diagram matches the actual public state-agency flow from Front Door/WAF to App Gateway/APIM and then Functions, Storage and Cosmos. Some apps/APIs are meant to be public, so if the diagram shows everything private it's not accurate. Final note could say architecture documentation exists with the listed interfaces; only call it current if the version was actually reviewed. Cross-reference #14/#15/#23/#24/#25, rather than request 5 diagrams separately.

---

### 3. Auditable Events Form (p.1; pp.3-8)

Very important not to confuse this with STARS: NAC's form was filled in **2023** and reportedly lives in the NAC Audit and Accountability SOP dated July 23, 2024. The exact same annual-review request was repeated in platform, database, application, SIEM, threat hunting, attribute analytics and alerts. My fix is to keep one parent item HERE. Document whether the app team answered the 9/29 request in column N or O. If no reply, state that as a procedural fact, not seven separate Partial ratings. If the AU matrix lists a required event that truly isn't collected, document that specific missing source here. Final text angle: form exists for Prod and Pre-Prod, the Splunk team requested annual review, existing log transport is separately supported in other controls.

---

### 4. Data Flow Diagrams (p.1)

Both application descriptions explicitly say DFD is included in SSP. The September ISD request is for an UPDATED flow if anything changed, not for a missing DFD. The useful thing is mapping state-agency auth, APIM, web/Function processing, Cosmos, Storage, PII and public/private paths; the network architecture diagram and DFD should tell the same story. If the application team didn't return a revised DFD, that by itself is document-currency, not a proved absent security boundary. Final wording: existing SSP data-flow diagrams document application flows for NAC; identify a specific wrong/missing flow only if the diagram review actually found one.

---

### 5. Network Segmentation (p.1)

Good existing positive observation: ISD October 16 identified **VNets and Network Security Groups** in Prod and Pre-Prod and said this item would be marked Fully Implemented. We needn't ask whether NAC uses VNet again. NSGs are a real segmentation mechanism, though NSG existence is not proof every PaaS backend route is segmented. Final could identify implemented VNet/NSG network filtering and relate the resources to the architecture. Specific review of subnet associations and private endpoints is in the same network grouping as #14/#15/#25. Don't claim every service has a private endpoint because the PDF doesn't show that.

---

### 6. Use of GFE for Application Development (p.1)

The October 16 action asks whether Government-Furnished Equipment is used for development and maintenance. I don't see a substantive app-team answer in the scan. The thing this asks about is developer workstations/contractor device rules, NOT whether NAC Azure PaaS has VMs. Look for the applicable enterprise policy/approved device inventory, then use inherited compliance if supported. No evidence of any unauthorized personal laptop appears, so don't invent a GFE violation. Final cell should distinguish the unreturned GFE annual question from an actual policy failure. No new broad questionnaire if the annual round is closed.

---

### 7. Change Control Board (p.1)

The application response and October 16 ISD note identify a real NAC change: **CR#202609031423**, processed around September 10, 2026. Strong example of actual CCB workflow. Use the ticket/approval as evidence rather than merely "we follow CCB." Prod is described more specifically than Pre-Prod, so don't manufacture an exact Pre-Prod approval. Final direction: NAC uses established CCB workflow for production changes and the annual review identifies that specific change as sample supporting evidence. Remove future tense ("will be Fully Implemented") only after confirming the source approval status.

---

### 8. Encryption in Transit (p.1; reviewer 10/29)

Key correction Mike already raised: Azure reports minimum inbound TLS **1.2** but that does NOT mean TLS **1.3** cannot be negotiated. We previously observed a TLS 1.3 handshake at the public website, and the app says Function/Web Apps require HTTPS with minimum 1.2. These can both be true if Front Door/gateway terminates the public session. Don't call a certificate "TLS 1.3"; it's the negotiated connection protocol. Final cell: documented Azure minimum 1.2 and HTTPS-only settings, and correct the prior inference that 1.3 is absent. Include the public 1.3 observation only if the capture/test evidence is retained. Frontend, backend and SCM/deployment endpoints can have separate TLS settings. This is correction of analysis, not a proved vulnerability.

---

### 9. Encryption at Rest (pp.1-2)

Actual resource counts: **26 Prod Storage Accounts + 2 Cosmos**, **27 Pre-Prod Storage Accounts + 2 Cosmos**. Azure review says encryption at rest enabled, Storage with Microsoft-managed/platform-managed keys, Cosmos with service-managed keys. It also says **22 of the 26 Prod Storage Accounts** have extra Infrastructure Encryption enabled. Don't call the other four "unencrypted": baseline platform encryption and a second infrastructure layer are different. Final statement should identify baseline encryption and distinguish additional layer coverage. The old Planned label conflicts with app/ISD evidence. Any CMK concern is separate #10 and #36 and depends on actual PII scope and governing requirements.

---

### 10. PKI Management (p.2)

October 16 ISD already documented what key type is in use: platform-managed Storage keys and service-managed Cosmos encryption. The real unanswered question is which resources hold PII and whether USDA/FNA customer-managed keys (CMK) are required and actually enabled. No reason to imply all resources have no encryption. My final-cell wording would say the provider-managed encryption configuration is documented, while CMK implementation and PII applicability are not established by this particular response. Need actual policy/data inventory before calling that a violation. Don't manufacture a blanket CMK ETA for all accounts.

---

### 11. VM/Server Hardening (p.2)

Strong N/A, but define the boundary. Both NAC Prod and Pre-Prod responses say no customer-managed virtual machines/guest OS; just PaaS databases and Functions/web apps. ISD October 16 already chose Not Applicable for VM hardening. Final should say exactly that rather than "NAC has no operating systems" (Microsoft obviously runs the infrastructure). PaaS hardening is still valid under Cloud Platform Hardening. Don't accidentally apply this N/A to STARS, which DOES have VMware guest VMs. Same justification can be used consistently in #19 Host Audit Logging, #22 Endpoint AV, #27 OS Vulnerability Scanning, and #28 Container Scanning if no such workloads exist.

---

### 12. Cloud Platform Hardening (p.2, pp.5-7)

The scan contains both older concern and newer positive evidence. Old narrative: Defender showed unhealthy configuration settings, so ISD said Partial until remediated or deviations documented. Newer October 16 entry: app team enabled CIS 1.3.0, ASC Default, FedRAMP moderate and NIST SP 800-53 Rev5 initiatives, with weaknesses tracked in Vulnerability Management. Defender Oct 19: **Production 35 weaknesses = 1 High + 4 Medium + 30 Low**, **Pre-Prod 37 = 1 High + 5 Medium + 31 Low**. These are configuration findings, not necessarily all CVEs. My final line would credit Defender/benchmark assignment and active findings management, while accurately acknowledging the findings. Don't write "everything compliant" or pretend all findings overdue. Need only bring forward a specific open-overdue recommendation or accepted risk if the internal tracking establishes one. Link control #42 instead of repeating every recommendation.

---

### 13. Cloud Service Offerings (p.2)

The app's row isn't a clean service catalog, but the other entries identify actual Azure services: App Service, Functions, Storage, Cosmos DB, Front Door, Application Gateway, API Management, Event Hub, Key Vault and related tools. This is useful evidence of hosting model. My conclusion should list the in-scope Azure PaaS offerings and refer to the SSP/inventory, not start from "no response." If the checklist requirement refers to authorized cloud service offerings, use the agency authorization boundary, not simply the Microsoft product name. Probably quick close once resource types are reconciled to approved SSP. Don't conclude every enabled Azure feature is compliant just because Azure itself holds an authorization.

---

### 14. Firewall/IDS/IPS (pp.2-3, Mike feedback)

Older 2023 application text describes WAF in place EXCEPT APIM, plus mitigations and a high-cost redesign discussion. More recent source shows Azure Front Door WAF and Application Gateway WAF policies, with API Management ACLs and network restrictions. Mike explicitly said APIM's lack of a direct WAF had been worked through with ISD given cost and other measures. His suggestion to consider Partial should be weighed against the actual prior validation/accepted exception, NOT applied automatically. What I'd correct: distinguish network firewall/IDS/IPS from web-layer WAF and APIM; record current gateway and ACL coverage and the APIM exception if approved. Final note should acknowledge documented layered boundary defenses. A policy resource alone does not prove every ingress route passes it; conversely one APIM carveout does not prove boundary security absent. Use one map of protected ingress and reference #15/#25.

---

### 15. Web Application Firewall (pp.2-3, Mike feedback)

**Actual infrastructure is described**: October 16 ISD inventoried two Front Door instances with WAF policies and two Application Gateways with WAF policies. Prod and Pre-Prod have separate policy resource groups. Don't just repeat old phrase "WAF except APIM" as the whole current environment. Reviewer corrected our question asking whether NAC is internal: **NAC Prod and Pre-Prod web apps/APIs are externally accessible to state agencies**. Delete that question. Need represent WAF coverage of actual external URLs and APIM public API traffic; frontend WAF/route association and rule mode (Detection vs Prevention) are what matters. If APIM not covered by WAF, prior ISD review/compensating ACLs are the relevant context. Final direction: existing Azure Front Door and Application Gateway WAF policies implement web protections in NAC, and APIM protections are described separately. Avoid writing either "no WAF" or "every API is behind WAF" without route evidence.

---

### 16. Least Privilege for IAM (p.3)

Source has actual role assignments for different Azure and NAC groups: app support, security readers, Azure Admins/monitors, networking, GitHub-related and other environment-specific RBAC roles. Mike rightly pushed back on asking the app team "what other roles exist?" We can see role assignments with authorized read-only Azure IAM access. The real question is whether assignment scope/permissions fit duties, especially Owner, Contributor, privileged service principals and managed identities. My final note would describe distinct Azure/Entra RBAC administrative/support/read roles as an implemented role separation model, then include a specific exception only if an excessive assignment is identified. Don't confuse app-level user permissions with subscription-level privileged IAM. No generic ask to list roles again.

---

### 17. SSO for Cloud Access (P Accounts) (p.3)

Strong existing ISD October 16 observation: access to Azure subscription uses **P accounts**, Entra/Azure AD-integrated SSO and eAuthentication enabled for Azure access; the application narrative mentions enterprise PIV/SSO. This addresses the cloud platform admin sign-in control. Don't accidentally imply external state-agency NAC users sign into Azure Portal with P accounts. Final: enterprise SSO/eAuth applies to privileged Azure environment access. No separate implementation gap just because we haven't listed every P account individually. If exceptions/emergency accounts are relevant, cite them from the actual authorization record, not speculation.

---

### 18. Platform Audit Logging (pp.3-4)

The app and ISD statements say NAC Prod and Pre-Prod are connected to Splunk, including Azure subscription/platform event streams. Some phrasing says all logs forwarded; that claim is too broad without sources but there's concrete Splunk integration already documented. I would write the Final Validation in terms of actual Azure Activity/diagnostic/platform sources received and centrally monitored. Do NOT repeat the 2023 AEF paperwork paragraph here. Keep it under #3. Pre-Prod implementation copied "Production" in some places; fix literal copy errors so the final cell is clearly about that environment. One recent Splunk source sample is more compelling than another application-team answer to whether Splunk exists.

---

### 19. Host Audit Logging (p.4)

No customer-managed VMs/guest OS in NAC PaaS boundary; ISD October 16 already says N/A. Important to be precise: this is *host/OS agent logging* not Azure App Service platform diagnostic logs. Final = not applicable to NAC hosting boundary because no app-managed server OS. Separate logging responsibilities live at #18, #20, #21, #32 and #49. Don't say "logging not applicable" broadly.

---

### 20. Database Audit Logging (p.4)

Existing application narrative says Production database and Function App logs are shown in Splunk dashboard, with subscription logs forwarded. Pre-Prod wording seems copied from Production, which needs a cleanup and any evidence specific to Pre-Prod rather than claiming Prod sample covers both. The 2023 AEF is asked for again, but that is only one parent annual document request. For Final Validation I would say ISD reported database-related logs being forwarded into Splunk and monitored, with the audit matrix handled under #3. Don't claim every Cosmos DB operation/query category is being logged from this generic sentence. If an individual mandatory database audit event is absent, that is a real finding and should be tied to an event class.

---

### 21. Application Audit Logging (p.4)

This is not exactly the same as #20. Function/Web App request, error, auth/security and application events are the sources, as opposed to database audit categories or subscription activity. App team says Application and Function App logs are forwarded to Splunk; ISD reviewed dashboard records. Good control evidence. Don't write identical "all logs real-time" paragraphs in platform, database, app, SIEM and analytics. Final should be source-specific: NAC application/Function log streams feed central Splunk monitoring and AEF review is tracked separately. If Pre-Prod cell accidentally says Prod, fix grammar/target environment. Don't invent that *every* application event is ingested.

---

### 22. Endpoint Security/AV (p.4)

October 16 ISD says there are no customer-managed NAC VM/endpoints requiring installed antivirus. Source also says Defender enabled for resource types, but that should mean Azure PaaS/Defender protections, not that Defender for Endpoint agents are installed on nonexistent guests. N/A for traditional host AV is sensible for NAC hosting scope. It does NOT mean developer workstations don't exist or are exempt from corporate endpoint protection. Final one-liner can cross-reference #11 no-VM premise and #29 Defender for Cloud managed service protections.

---

### 23. Storage Security (pp.4-5, Mike feedback)

The October 16 ISD storage review is detailed, not just a missing answer. **Prod 26 storage accounts:** 3 upload-style accounts allow public network access from *all* networks, a fourth has selected VNets/IPs, 22 others have selected VNet exposure. **Pre-Prod 27:** 3 upload-style accounts all networks, one account's public access disabled, remainder selected VNets. Application team was asked whether broad access is actually required and business/architecture rationale.

Important distinction for final: Azure Storage **public network access** is different from allowing *anonymous reads* to blobs. Need not assert PII is world-readable; look at publicNetworkAccess + network default rules + allowBlobPublicAccess + private endpoint + auth + secure transfer. An all-networks endpoint may still require strong authentication. Mike pointed to APIM/storage architecture and cost. I would put the actual count/restriction observations in final, identify which all-networks exposures might be unnecessary, and record any previously accepted compensating design. Real gap means a required restriction absent for a resource, not the word "public" in isolation. Names/IPs belong in the internal worksheet, not GitHub.

---

### 24. Database Security (pp.4-5, Mike feedback)

Both environments have **two Cosmos DB accounts**. ISD saw TLS minimum 1.2, service-managed encryption at rest, and selected VNet/IP allowlists with public-network access enabled. Some special entries include a listed 0.0.0.0 value and portal/middleware IPs; do not post raw IP allowlists here. The 0.0.0.0 Cosmos option should be interpreted per Azure service behavior, NOT as automatic proof of unrestricted open access. Microsoft Cosmos **supports private endpoints**, as Mike asked us to research. The app's choice of a selected-public-endpoint model is a design/control decision, not impossibility of private link. Final: identify the implemented encryption and firewall/VNet controls and separate the question of required public routes and CMK for PII. Don't say a private endpoint has been deployed if evidence doesn't show one. Don't treat existence of provider-managed keys as absence of encryption.

---

### 25. Limiting Public Access (p.5, Mike feedback)

Big source contradiction: app wrote "No part of NAC subscription is publicly accessible due to VNet and APIM," while ISD Oct. 20 enumerated resources with **public network access enabled**. Prod includes App Services/slots, Cosmos, Function, Key Vault, Logic App and multiple Storage Accounts; Pre-Prod includes additional service categories and 26 Storage Accounts with public access enabled (one disabled). Some App Config/Event Hub resources were explicitly disabled. Both lists need the precise current inventory for resource-level decisions.

Mike clarified NAC **must** have external web/app/API entry points for state agencies. Public access by itself is not a deficiency. Our earlier ISD discussion documents APIM-storage private link improvements and a cost-based choice not to move APIM to premium/VNet, with other controls already considered adequate for that path. The final cell should replace "nothing publicly accessible" with actual inventory, expected web/API ingress and back-end restrictions. Any concrete unnecessary public backend is a targeted gap, not all public apps. Reuse #14/#15/#23/#24 instead of contradictory paragraphs.

---

### 26. Web Application Scanning (p.5)

Real evidence, not just vendor onboarding. Current ISD 10/19 says **NAC_QueryTool-TEST** and **NAC_Dashboard-TEST** are onboarded to Invicti. Their last scans were **10/16/26**; vulnerability-management detail lists **2 Medium findings for each**. Earlier application text says Netsparker/Invicti integration complete and all web apps scanned on a regular basis. So I should NOT say zero vulnerabilities, and should not claim Production coverage just because TEST targets were scanned. Better final: Invicti DAST is deployed and has executed recent scans on the documented NAC test apps; findings go into vulnerability management. The two medium findings on each target are separate remediation items, not proof scanning isn't implemented. Look at inventory of all active targets if needed, but one updated scanning report is better than generic "confirm you use Invicti."

---

### 27. Operating System Vulnerability Scanning (p.5)

No customer-managed OS in NAC hosting boundary, so standard guest OS Nessus scanning N/A. ISD 10/19 specifically states NAC Prod and Pre-Prod have no VMs/OS. The actual vulnerability assessment of PaaS services happens under Defender for Cloud, Invicti and SonarQube, not by pretending Azure PaaS is scanned like an agency-owned Windows Server. Suggested Final Validation: "NAC uses Azure managed PaaS without customer-managed guest operating systems. OS vulnerability scanning for VMs is Not Applicable; application and platform scanning remain implemented under their own controls." Don't overlook an out-of-bound build runner, but no such host is identified in source.

---

### 28. Container Scanning (p.5)

Both app descriptions say **no containers**, and 10/19 ISD says mark Not Applicable for Prod and Pre-Prod. Unlike STARS (OSA/ORA deployment issue), no contradictory NAC container reference appears in this scan. The clean answer is a scoped N/A: NAC runtime inventory contains no application-owned containers/container registries in this assessment. Don't make statements about Azure-managed internals or every CI/CD build stage if we haven't inventoried them. Can close without more app questions unless the architecture changed.

---

### 29. Cloud Platform Security Scanning (p.5)

App team says Defender for Cloud is fully implemented for NAC Prod and Pre-Prod; October 16 ISD refers to assigned CIS 1.3.0 and ASC Default policies and other agency benchmarks. This is operating security assessment, not just a tool license. Source also has unresolved security configuration recommendations, so final should say Defender performs cloud posture/configuration monitoring and the actual findings go through Vulnerability Management. Distinguish #12 hardening (enforcement/configuration) from #29 scanning (ongoing assessment). The existence of 35/37 recommendations doesn't mean scanning failed. If something is actually unsupervised/unmonitored, identify the specific Azure resource/plan or excluded scope.

---

### 30. Static Application Security Testing (p.6)

Strong evidence: app says **SonarQube scans source code on every commit** and SAST/DAST integrated with CI/CD. ISD 10/19 says SonarQube onboarded, no identified vulnerabilities or security hotspots in the cited codebase snapshot. This is not "tool mentioned", this is actual commit cadence and result. Final line could credit SonarQube automatic SAST scanning each commit with findings tracked through the vulnerability program. Caution: a scan of one repo does not prove every historical branch and dependency is covered or that a release is automatically blocked; don't overstate the gate if no evidence. If zero vulnerabilities from dated 6/18 snapshot, make date explicit. And don't confuse SAST with Invicti DAST.

---

### 31. Code Repository (p.6; Mike feedback)

ISD 10/19 asked whether NAC Code Repository is **FNA Azure GitHub**, separate requests routed to N/O. Reviewer already said NAC uses FNA GitHub and asked us to check with Dom or JP **internally before asking the app team**. Best edit: no generic question "Do you have a repository?" because FNA GitHub is already understood. Use approved GitHub repo inventory/owner evidence (whatever is in agency's code tools) and differentiate repository access/branch protection from the question simply asking which repo is used. Final direction: enterprise FNA GitHub is used for NAC source management; exact source and ownership should be linked in internal evidence. Don't accidentally identify this personal test_scripts repository as the agency source-code repo.

---

### 32. Security Information Event Monitoring (p.6)

NAC Prod and Pre-Prod are integrated with Splunk and application team says logs analyzed in real time. Initial ISD repeats 2023 AEF question. This is the SIEM control, so evidence is *central monitoring* and event correlation/alerts, not just receiving Azure subscription events. A final line could say Splunk ingests the documented NAC security and activity sources for ISD monitoring and response. Do not write "all logs" unless source matrix supports it; likewise not a gap just because the 2023 form review remains an unanswered annual question. Cross-reference #3. For each environment note actual Splunk source/index if the peer has read access; don't invent a tested alert action.

---

### 33. DevSecOps Tools (p.6; Mike feedback)

The 10/19 ISD question asks what DevSecOps tools are used for development, maintenance and deployment. But we already have **FNA GitHub**, **SonarQube**, **Invicti**, **CI/CD pipelines** and **Defender for Cloud** documented in other controls. Mike said after checking FNA GitHub with Dom/JP, ask only about tools beyond GitHub, if any. Do not make this into "app team gave no list therefore DevSecOps absent." Final angle: NAC uses enterprise code repository and automated CI/CD with commit-triggered SAST and recurring DAST; cloud security monitoring is handled separately by Defender. If we don't have the pipeline platform name, don't invent Jenkins, Azure DevOps, or GitHub Actions. It's okay to say CI/CD pipelines without naming orchestrator.

---

### 34. Multi-Factor Authentication (p.6)

October 16 ISD notes Azure environment only accessible via **P accounts**, which use Azure AD/Entra SSO and eAuthentication enabled for Azure access; app says AD/SSO enforced. Based on prior review, ICAM/eAuth supports phishing-resistant MFA for applicable users. Crucial distinction: platform admin sign-in is not automatically the auth method for state agencies using NAC's public web app. Final should describe enterprise P-account MFA/eAuth within admin scope and separate external app populations if the control applies to them. Don't write all NAC users are PIV users without application user-population evidence. Identity controls can cite one shared enterprise SSO/MFA source instead of 5 repetitive paragraphs.

---

### 35. Password Policy (p.6)

App team wrote same "fully integrated with AD, SSO enforced" under Password Policy, which is actually not a password policy description. The inherited enterprise Entra/ICAM policy is probably the control. Need write a better final fact: privileged NAC access uses Entra/eAuth centrally controlled auth/password policy for covered accounts. Do NOT claim we verified exact minimum length, lockout, rotation or local service credentials from generic SSO sentence; those details aren't in this PDF. Passwordless/PIV/SSO paths can reduce use of traditional passwords but do not eliminate local account concerns automatically. If Mike's evidence already covers inherited standard, use it; not another app-team questionnaire.

---

### 36. PII Storage and Protection (if applicable) (p.6; same as #9/#10)

Existing app says PII in Azure NAC is protected and encrypted. October 19 ISD gives actual storage/Cosmos counts and says encryption is enabled with Microsoft-managed Storage keys and Service Managed Keys for Cosmos; then asks to implement CMK if those resources hold PII. Important: **don't claim every Storage or Cosmos account contains PII** simply because NAC uses sensitive data. Need data classification. Also, use TLS note correctly: a 1.2 *minimum* doesn't mean 1.3 is disabled. Final should state documented provider-managed at-rest encryption, restricted access controls and the separate CMK policy-applicability question. Avoid the broad statement "fully encrypted and all controls pass" unless PII store inventory and access are actually mapped. Link #9/#10/#23/#24; no duplicated 29-resource CMK ask.

---

### 37. Federated Identity (if applicable) (p.6)

App says Azure cloud is integrated with AD/SSO; ISD October 16 specifically documents Entra (Azure AD) P accounts with eAuthentication enabled. This is good enterprise federated identity evidence for NAC administration. Final: NAC Azure management uses enterprise identity integration and SSO through Entra/eAuth for privileged accounts. If the application itself federates state-agency user identities, that is separate and is not proven by P-account portal SSO. Do not mark a federation gap because we haven't seen public end-user login details; just be precise about scope of the documented control.

---

### 38. Device Posture-Based Access (p.6)

The app team says "no client devices deployed in environment"; ISD 10/19 proposed Not Applicable because no VMs or client devices within NAC Prod or Pre-Prod. Need be careful here: a PaaS environment indeed doesn't run app-owned desktops, but *users access NAC from devices*. If this checklist requirement literally concerns client-device security posture before access, lack of NAC-hosted devices alone does not establish not-applicable. Previous zero-trust work distinguished guest VM existence from conditional-access posture enforcement. My final note should say there are no NAC-hosted client devices/VMs, and therefore NAC-hosted device management is N/A; do not automatically assert risk-based conditional access is enabled for every external state-agency client. If reviewer accepts scoped N/A, use exact scope. This is a concept clarification, not proof of missing device enforcement.

---

### 39. Software Asset Inventory Automation and Reconciliation (pp.6-7)

Current NAC inventory is subscription/SSP/CM Plan based because Azure PaaS has no agency-managed VMs. ISD Oct 19 wrote this item relates to **Tanium onboarding** for detecting software running and suggested N/A where no VMs exist. That is reasonable for traditional Tanium endpoint software inventory, but the broader control may still require cloud resource/service inventories. Distinguish them: Tanium agent scanning N/A on guest OS; Azure Resource Graph/CMDB inventory applies to PaaS resources. Final can cite automated cloud resource inventory and explain that guest software agent reconciliation isn't applicable to NAC hosting. Don't say no software assets exist simply because there is no VM.

---

### 40. Threat Hunting (p.7)

Application text says "Waiting for ISD to complete testing of threat hunting tools, not NAC responsibility." That's a *service ownership* statement, not a documented hunt result. ISD 9/29 again repeated AEF 2023 request. What I would put in final: threat hunting is provided as an ISD/enterprise security capability and STARS/NAC app team doesn't administer hunting tools; NAC log telemetry is onboarded to Splunk and vulnerability/alert mechanisms exist. Do not call it N/A merely because it is inherited. If no proof of any NAC-specific hunt, also don't pretend a hunt was executed. Reviewer said the form-only question belongs once under #3, so no duplicate Partial here. We need only an inherited SOC source/reference if standard shared-control evidence is accessible.

---

### 41. SDLC Security Capabilities (p.7)

This row basically repeats the good evidence from #30 but across the SDLC: **SonarQube source-code scanning every commit**, **Invicti Dev daily / Test weekly / Pre-Prod monthly**, CI/CD automation for deployment, security checks integrated. ISD 10/19 wrote the control would be marked Fully Implemented. Best final wording is the actual mechanics, not just the rating: NAC has recurring static and dynamic scanning in the stated environments and automated source analysis linked to commits. The one thing I don't want to overstate: did CI/CD actually BLOCK a release when a scan fails, or simply trigger the analysis? Don't claim blocking gates if the source doesn't say. The scheduled testing is clear, so this is probably a straightforward close on existing technical descriptions with findings tracked under #42.

---

### 42. Vulnerability Management (p.7)

This is another substantive completed work item, not a blank questionnaire. ISD's dated October 19 results: **no applicable Nessus/compliance scans** for PaaS NAC; Invicti tested **NAC_QueryTool-TEST and NAC_Dashboard-TEST on 10/16/26, 2 Medium findings EACH**; SonarQube scan 6/18/26 reported **0 vulnerabilities and 0 Security Hotspots** in the reviewed code; Defender for Cloud reported **35 Prod security configuration weaknesses** (1 High, 4 Medium, 30 Low), **37 Pre-Prod** (1 High, 5 Medium, 31 Low). The source is specific enough to write a real Final Validation note. The system has actual AppSec and cloud posture scanning, with findings.

Don't merge the four categories and call them '39 CVEs' or all overdue. Invicti findings might be app vulnerabilities; Defender's configuration weaknesses might be benchmark deviations; SonarQube zero is its specific dated scan, not proof no defect anywhere. The key is existing owner tracking and remedy/exception status. Final angle: NAC is covered by enterprise Invicti, SonarQube and Defender scanning, and dated results identified named issues for vulnerability management. Escalate an actual past-due weakness only after checking its due date and owner, not simply because a scanner found it.

---

### 43. Attribute Visibility/Analytics (p.7)

The app response says Azure analytics enabled for logging and subscription activity; events go to Splunk and diagnostic/security logs are available. We can say there is central visibility and Azure-native analytics, not necessarily advanced behavioral analytics. The implementation notes also mention NAC EA Crosswalk, IAL/AAL/FAL, which belongs more to Identity Risk Profile and seems copied into some fields. Clean these misplaced paragraphs in final. A final note could say Azure diagnostic/subscription analytics and Splunk provide event visibility; the 2023 AEF question is tracked under #3. Don't conclude machine-learning behavior analytics deployed or missing unless this particular requirement calls for it and there is actual tool evidence.

---

### 44. Identity Risk Profile (p.7)

NAC EA Crosswalk completed, **IAL, AAL and FAL determined/evaluated**, with a dated enterprise architecture crosswalk reference in the scan. October 16 ISD also reports Azure access only via P accounts, Entra SSO, and eAuth. That's useful identity-assurance evidence. But identity assurance level = strength of proofing/authentication, **not automatically a continuous identity risk score**. Final should identify the reviewed assurance-level determination and inherited ICAM/eAuth model. If control is asking for dynamic risk assessments, do not claim Advanced risk profiling just because the crosswalk exists. Equally don't say 'unknown' for everything: we have a documented enterprise identity assessment. Reuse the same source under #34/#37 as applicable.

---

### 45. Automated Access Revocation (p.7)

Application says no deprecated accounts currently exist and NAC project team manages its members; off-project access removal is handled by OIT. ISD October 16 ties privileged Azure access to P accounts/Entra/eAuth SSO. This supports centrally managed account lifecycle, but the statement "deprecated accounts not present" doesn't prove automatic entitlement removal. Need not manufacture a failed termination test, but don't claim everything is automatically revoked either. Final line: project access is managed through centrally administered enterprise identities and OIT handles removal of departed members; no stale account was specifically identified in the current record. If reviewer wants automated mechanism, point to Entra provisioning/deprovisioning/HR lifecycle evidence rather than this app narrative. One specific test/ticket could close; no broad new team questionnaire.

---

### 46. Database Backup (p.7)

This is a real item the initial ISD asked about: **2 Azure Cosmos DB accounts** in each of Prod and Pre-Prod. On October 19 ISD noted it was unclear how NAC backs them up and asked for implementation. Don't fill the Final Validation cell with "Cosmos backs up automatically so Fully Implemented" without verifying the actual Cosmos account backup POLICY. Azure Cosmos may use periodic or continuous backup depending on configured mode, and retention/restore objectives are distinct. The app had already supplied database accounts and platform choice, so the remaining issue is which mode/retention/restore applies.

Final angle could state: 'The NAC assessed database services are Azure Cosmos DB and the annual review identifies the two accounts per environment. The implementation description did not document the configured database backup and restore policy.' That is a precise documentation limitation, **not evidence backups have never occurred**. If peer has reader in Cosmos Backup & Restore/Continuity, use that read-only configuration and write the actual mode. This belongs with resilience/RTO-RPO, not Key Vault or WAF.

---

### 47. Log Alerts for Policy Changes (pp.7-8)

Another 2023 Auditable Events Form repeat. We already have central Azure/Splunk logging evidence, so this is not automatically a second logging gap. What the control *actually asks* is whether security-policy changes (Azure Policy, network rules, WAF, access settings, maybe RBAC) trigger appropriate event/alert behavior. Final should say the relevant Azure/ISD Splunk monitoring exists and give a specific policy-change detection or alert if available. If all source provides is generic 'Splunk onboarded', don't assert a tested change-alert rule. But per Mike, don't mark Partial JUST because the AEF response didn't arrive. Put paperwork under #3 and a verified missing alert under #47 only if one is actually absent. Check Azure Activity/audit category and Splunk alert definitions internally.

---

### 48. Alert Email Address (p.8; Mike feedback)

October 19 ISD asked app team to list the POCs that should receive NAC security issue alerts, with response in Prod N and Pre-Prod O. Reviewer explicitly says first check with **Hunter and Celeste** for the actual **Splunk distribution lists/alert recipients**; then ask the app team to affirm that those people are still the correct operational contacts. This is not evidence NAC has no alerting. Really practical next action: look at a real Splunk alert action/recipients and match that to application support roster, then record the alias in the **authorized Excel** (not public GitHub). If annual app reply absent, note that under Final Validation, but don't declare security alerts disabled. Correct the grammar: 'distribution addresses used for NAC security notifications', not 'any emails that might be used'.

---

### 49. Diagnostic Logs are not enabled (pp.7-8, historical checklist title)

The control title is literally NEGATIVE, but the app response elsewhere says **Azure analytics, subscription diagnostic/security logs and Splunk ingestion are enabled**. So I would not paste the title into Final Validation as an assertion that diagnostic logs are off. We need to interpret the actual requirement as diagnostic logging enabled and routed. Azure App Service, Function Apps, APIM, Cosmos, Storage and activity logs can have different diagnostic destinations/categories; not every source is automatically on just because Log Analytics exists. Final angle: NAC uses Azure diagnostic and security log monitoring with FNA Splunk forwarding for documented sources. If a specific diagnostic category or critical resource is disabled, name it. The 2023 AEF review is recorded #3; don't manufacture a standalone 'not enabled' failure. This should get a wording correction to positive capability in the actual Excel if allowed.

---

### 50. Other: API key rotation and ISA (p.8; Mike feedback)

THIS IS THE MOST OBVIOUS DOCUMENT/POLICY CONFLICT WORTH HANDING OFF. App team explicitly AGREED in the supplied narrative to **proposed 2-year API key rotation** (partly operational cost and onboarding new state agencies). ISD's October 19 note says the relevant Interconnection Security Agreement (ISA), Part II, STILL says keys must rotate **annually**. The original action asked if the 2-year interval is in production and whether the signed ISA has been amended/approved, plus any plans for shorter intervals.

I should not say the 2-year interval is "approved" just because the app agreed or ISD discussed. Per Mike's feedback, reach out to **Mike Chapman (RMF POC)** to establish which signed ISA terms currently govern; if unchanged, annual remains the documented agreement until amended through the proper process. This affects each state/interconnection agreement and key inventory. Suggested final: 'The NAC application team proposed and accepted a two-year API-key rotation interval for operational reasons; the ISD annual review identified a discrepancy with the existing ISA that specifies annual rotation. The proposed practice and governing agreement are not yet documented as aligned.' Only claim an actual failure if logs show a key exceeded the contractually required interval without an approved exception. Unlike generic unanswered forms, this discrepancy is real and should be explicitly in Final Validation.

---

## Notes to myself on how I'd actually edit the Final Validation cells (not another app questionnaire)

### What should sound like a concluded observation
- **CCB:** Named September 2026 NAC change request exists; use approved ticket if status shown.
- **No-VM items:** NA with the specific Azure PaaS workload scope, not a vague "NAC has no OS" claim.
- **P-account SSO:** Oct 16 Entra/eAuth/privileged-account observation applies to Azure subscription admins.
- **AppSec:** SonarQube on every commit, Invicti periodic environments, dated app scans, November? no, **October 16/19** NAC scanner results. Do not reuse STARS scan counts.
- **Cloud posture:** Defender plans/policy benchmarks are implemented and actively found 35/37 resource configuration weaknesses. That is a real control process even if there are findings.

### What really needs careful wording because the first draft was misleading
- **TLS:** The setting is minimum 1.2. The public handshake can be 1.3. "TLS certificate is 1.3" is wrong.
- **WAF:** Front Door and Application Gateway WAF policies exist. APIM/WAF coverage is a routing and exception question, not zero protection.
- **Public resources:** The old blanket "nothing publicly accessible" is wrong, but state agency ingress is intentional, and public-network access does not mean anonymous blob access.
- **Extra infrastructure encryption versus provider-managed encryption:** Four Prod storage accounts without the *extra* layer aren't necessarily plaintext.
- **Cosmos private endpoints:** Feature supported by Azure; existence of feature does not prove NAC enabled it.
- **SAST versus DAST versus posture:** SonarQube code scan, Invicti web DAST, Defender security posture. Stop using "scans all vulnerabilities" generically.
- **CMK:** Find actual policy and PII-bearing accounts before asserting that every resource is required to use customer-managed keys.
- **ISA:** Discussing two years does not amend signed annual requirement.

### In the Excel I would keep these facts in separate places
- **Initial Validation** should preserve dates and what ISD actually asked the application team. Don't silently rewrite history.
- **Technical Party POC Updates, N and O** are what we use to say whether the team answered the one annual review round. If no reply, document the precise unanswered request in Final Validation, NOT "Failed".
- **Final Validation** should contain concise factual conclusion and actual implementation evidence. If there is a concrete gap, tie it to a violated requirement, an affected resource, and any ticket/waiver status. Otherwise use supported implementation and inherited controls.
- **Additional Evidence** should hold authorized scan exports, approval tickets, current WAF route map and storage network settings. I don't want IP lists or privileged user lists in the GitHub scratchpad.

### Five example short Final Validation angles, still to be matched against the actual evidence

**WAF, both environments:** "ISD identified Azure Front Door and Application Gateway WAF policies and documented APIM/API boundary protections. NAC's public interfaces support authorized state-agency access. The APIM architecture was reviewed through prior ISD discussions of compensating controls." Do not write "every API is WAF enforced" unless route evidence is present.

**Storage, Production:** "ISD's October storage review identified 26 accounts, including three with public-network access from all networks, with remaining accounts using selected network restrictions. The public endpoint setting is assessed separately from anonymous blob authorization; the related app/business justification is documented within the annual review evidence." The last clause should be removed if justification was never actually supplied.

**Storage, Pre-Production:** "ISD identified 27 Storage Accounts, including three with all-networks access, one with public-network access disabled and others using selected network restrictions. This records the security configuration rather than implying unrestricted access to stored data." If inventory changed, update counts.

**Vulnerability Management:** "NAC is included in Invicti, SonarQube and Defender for Cloud reviews. The October 2026 results included two Medium Invicti findings on each of two TEST targets and 35 Production / 37 Pre-Production Defender configuration weaknesses, while the cited June SonarQube scan reported zero vulnerabilities and zero hotspots. Those findings are considered under the vulnerability remediation process." This is a strong factual summary, not proof all items were within SLAs.

**API-key / ISA:** "The NAC team proposed a two-year API-key rotation interval, while the current ISA language referenced by ISD specifies annual rotation. Any change to the governing schedule requires formally approved ISA alignment; the proposal alone does not supersede the signed interval." Keep distinct from whether a specific key has actually exceeded its required rotation.

### Which exact screenshots/pages to open first when she's working in Excel
1. **PDF p.8:** API key ISA annual vs proposed two years; no other note needs more policy clarification.
2. **PDF p.4 and p.5:** Storage public network and Cosmos restrictions, counts; comparing to the "nothing public" claim.
3. **PDF p.2 and p.3:** WAF/APIM and existing 2023 architecture note versus newer gateway/WAF policy resources.
4. **PDF p.7:** the actual vulnerability figures and SAST/DAST scan schedules.
5. **PDF p.1 and p.6:** TLS 1.2 minimum and P-account authentication. Remember the separate public TLS 1.3 observation is from our earlier reviewer research, not proven solely by this 8-page PDF.

## Quick source / reference notes (to avoid making things up)

- **Primary**: user-shared eight-page NAC scanned checklist in this conversation. PDF page references given beside controls are approximate groupings where text continues across page boundaries.
- **Earlier ISD review**: [NAC 50-control comparison](https://github.com/Nathan-Luevano/test_scripts/blob/main/security-engineering/nac/nac_prod_preprod_checklist_review_2026-10-15.md), older photographs and proposed validation steps; don't automatically carry its statuses as current.
- **Mike's NAC feedback**: [12 reviewer issues and corrected technical approach](https://github.com/Nathan-Luevano/test_scripts/blob/main/nac_security_checklist_reviewer_feedback_responses_2026-10-29.md).
- **Azure App Service TLS**: https://learn.microsoft.com/en-us/azure/app-service/overview-tls
- **Azure Storage public endpoints versus anonymous blob access**: https://learn.microsoft.com/en-us/troubleshoot/azure/azure-storage/blobs/networking/storage-network-security-faq
- **Cosmos DB private endpoints**: https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints
- **Azure Front Door protecting API Management**: https://learn.microsoft.com/en-us/azure/api-management/front-door-api-management

### Handoff honesty / unfinished bits
What I have genuinely *compiled* here: the dated resource counts, relevant October ISD statements, scanner results, known reviewer corrections, and the concrete architecture/ISA discrepancy. What I have **not** newly tested: a live Azure resource inventory, every WAF policy route, today's actual scan remediation state, every Splunk diagnostic source, or a signed new ISA. Those are implementation/evidence checks, not excuses to erase everything the team already documented.

I would tell her: **start from the documented controls and only carve out an actual deficit when there's evidence of something required and missing.** Don't send 50 follow-up questions. Tidy the actual Final Validation cells and let the source/owner explain the exceptions.

*(Personal rough notes. It is okay if some phrasing here is still half-finished; the Excel Final Validation needs clean, dated and evidence-backed language.)*
