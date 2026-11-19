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

