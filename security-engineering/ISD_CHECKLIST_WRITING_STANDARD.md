# ISD Security Engineering Checklist Writing Standard

**Updated:** 2026-12-11  
**Applies to:** PROD and Pre-Prod Initial Validation cells in NAC and future security engineering checklists.

## Core rule: ISD entries are independent security observations

A dated **ISD:** entry must say what is true or supported by actual configuration evidence, direct internal inspection, an authoritative technical source, or an established application architecture. **Never quote or cite the checklist itself as evidence for the same checklist.** A self-reference is circular and does not validate anything.

Use one sufficiently detailed, declarative observation per control and environment. Preserve **specific technical findings, applicable configurations, important exceptions, reviewer-provided context, and established factual explanations** from the existing ISD text unless the reviewer explicitly asks to remove them or contrary evidence shows they are wrong. Do not arbitrarily shorten entries to a single generic sentence. Avoid repetition and unsupported expansion; preserve useful detail without turning the cell into a checklist of tasks.

### Evidence hierarchy

1. **Direct configuration evidence:** Azure Resource Graph output, Azure Portal settings, relevant connected services, or an independent scan. Write `NAC Pre-Prod uses...`, `NAC has...`, or `The reviewed resources are configured...` only when the observed result actually supports it.
2. **Verified architecture/operational fact:** Such as NAC's external state-agency web/API use or an established APIM/WAF exception discussed with ISD. State the fact naturally, without referring to its checklist row.
3. **Microsoft service behavior:** Explain a relevant platform fact (e.g. Azure Cosmos DB supports private endpoints, or a TLS 1.2 minimum does not disable TLS 1.3). **Do not mistake service capability for proof of an individual resource's configuration.**
4. **Unverified team assertion:** If necessary, attribute the assertion directly to the responsible team, not to an earlier checklist cell. Never convert an unverified assertion into an independently validated fact.

**Environment boundary:** PROD and Pre-Prod evidence are distinct. A Pre-Prod-only export is not evidence of PROD settings. If independent PROD evidence is unavailable, restrict the PROD ISD paragraph to independently established architecture/platform facts; put the missing technical check in a separate **ISD internal follow-up**, not inside the dated ISD statement. Never invent a PROD result.

### Required cell layout

```text
YYYY-MM-DD ISD: [Independent, affirmative, concise observation of what the
service or NAC environment is doing, with only the detail supported by evidence.]

Action Required: Application Team, please [specific information or rationale
the application team owns, when necessary].
Please provide a response in Technical Party POC Updates, column N.
```

- **NAC PROD** uses initial validation **column L** and response **column N**; **NAC Pre-Prod** uses initial validation **column M** and response **column O**. Spell these environment names exactly and consistently, including uppercase `PROD`.
- **ISD:** is observations only. No `pending validation`, `ISD will check`, `please confirm`, questions, or promises of future work. Do not cite `the NAC checklist` as evidence.
- **Action Required:** one precise, justified application-team request when truly needed. Keep the existing response-column instruction. Do not ask the application team for evidence ISD can get with existing read access. In the separate copy/paste working document, label **NAC PROD | Action Required** and **NAC Pre-Prod | Action Required** for every reviewed control; when no request is necessary, write **Not needed at this stage** outside the actual copy/paste cell, rather than inserting a non-action into the worksheet.
- **ISD internal follow-up** and **Status guidance** belong in working notes outside the copy/paste cell text; they do not belong in the dated ISD statement.
- When reviewing Mike's 12 specified controls, provide distinct, complete **NAC PROD observation**, **NAC PROD Action Required decision**, **NAC Pre-Prod observation**, and **NAC Pre-Prod Action Required decision** for each. For checklist controls outside the review scope, keep the existing ISD and application-team wording intact, unless separately instructed.
- Do not repeat the same application question across controls unless the scope differs materially.
- Do not declare a control fully implemented solely because Azure supports the feature.

## Example: Encryption in Transit

```text
2026-12-11 ISD: NAC Pre-Prod Storage Accounts, Cosmos DB and Event Hubs
have a configured minimum TLS version of 1.2. Reviewed App Services
require HTTPS, and APIM settings disable TLS 1.0 and 1.1. TLS 1.2 is a
minimum version, not a maximum, so compatible Azure endpoints also
permit TLS 1.3 connections.
```

**Technical nuance:** A `minimum TLS version = 1.2` permits TLS 1.2 and later supported protocols. Microsoft documents TLS 1.3 support in Azure App Service, Azure Functions (App Service-hosted), API Management and Azure Storage. Azure Storage supports TLS 1.3 but does **not** currently permit configuring 1.3 as the storage-account *minimum*. TLS 1.3 *support* is not proof that a specific NAC client connection negotiated TLS 1.3. Azure App Service's site and SCM (deployment) TLS settings are separate, and Azure Resource Graph may not return `siteConfig`; do not assert those minimum settings were inspected when they were not.

## Example: Database Security

```text
2026-12-11 ISD: NAC Pre-Prod Cosmos DB accounts have private endpoint
connection records and IP/virtual-network restrictions. Public network
access is enabled, but this does not mean the accounts allow
unrestricted or unauthenticated access.

Action Required: Application Team, please explain the architectural or
operational reason for retaining public network access for these accounts.
Please provide a response in Technical Party POC Updates, column O.
```

Private endpoint records do not alone establish that the connection is approved, in use, or that the public endpoint is disabled. Azure Storage public network access and anonymous blob access are separate settings. WAF policy presence alone does not establish attachment to every public route. RBAC role-assignment presence alone does not establish least privilege.

## Internal evidence and review

Keep the link to each relevant Azure query/export, portal inspection, owner correspondence, or technical reference in **reviewer notes** outside the cell. If the evidence does not establish a NAC-specific claim, do not manufacture one. Prefer a narrowly true factual observation and keep the unresolved check internal. Additional app-team questions belong only where the team must supply architecture/rationale not otherwise observable.

## Technical references (outside worksheet text)

- [App Service and Functions: minimum inbound and SCM TLS configuration](https://learn.microsoft.com/en-us/azure/app-service/tls-minimum-version)
- [Azure Storage minimum TLS requirements and TLS 1.3 support](https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-minimum-version)
- [Azure API Management TLS security](https://learn.microsoft.com/en-us/azure/api-management/secure-api-management)
- [Azure Cosmos DB private endpoints](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-private-endpoints)
- [Azure RBAC scope](https://learn.microsoft.com/en-us/azure/role-based-access-control/scope-overview)
