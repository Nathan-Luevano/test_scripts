# ISD Initial Validation Writing Standard

**Scope:** ISD Security Engineering checklists, including NAC and future PROD/Pre-Prod initial validation revisions.

## Mandatory cell structure

```text
YYYY-MM-DD ISD: [Concise declarative statement identifying the observed configuration,
documented application behavior, or other evidence-supported fact.]

Action Required: Application Team, please [specific question, response, artifact,
or configuration rationale needed from the application team].
Please provide a response in Technical Party POC Updates, column N.
```

- For **PROD**, use response **column N**; for **Pre-Prod**, **column O**.
- **Only include Action Required when application-team input is actually needed.**
- Statements under `ISD:` are **observations, not tasks, plans or validation work orders**.
- Do not write `pending validation`, `ISD will verify`, `we need to check`, `please confirm`, or a hypothetical unproven condition inside the dated ISD paragraph.
- Where a fact is from the **application team's submitted documentation**, attribute it: `The NAC checklist states...` or `The application team reports...`. Do not rebrand an assertion as an independently verified observation.
- Where a fact is from Azure Resource Graph, say `Azure configuration results identify...`. Do not infer runtime enforcement from cloud service capability, or infer all PROD resources from a Pre-Prod-only export.
- Separate the internal ISD/reviewer follow-ups from worksheet paste-ready text. Reviewer notes and status guidance belong outside the dated ISD paragraph.
- Do not add a question simply to fill the Action Required section. Avoid duplicate questions across controls.
- Retain dated entries and keep language concise and specific to the control.

## Encryption-in-transit example

```text
YYYY-MM-DD ISD: Azure configuration results identify a minimum TLS version
of 1.2 for the reviewed services. A minimum of TLS 1.2 permits TLS 1.3
connections where supported by the Azure service.
```

A TLS 1.2 **minimum** does not mean TLS 1.3 is disabled. Do not claim TLS 1.3 has been negotiated by a particular resource without supporting evidence. Microsoft documents TLS 1.2 as the default minimum for Azure App Service and Azure Storage; Storage supports TLS 1.3 but currently does not allow setting TLS 1.3 as the account minimum.

**References:**
- [Azure App Service TLS](https://learn.microsoft.com/en-us/azure/app-service/overview-tls)
- [Azure Storage minimum TLS](https://learn.microsoft.com/en-us/azure/storage/common/transport-layer-security-configure-minimum-version)

## Action Required example

```text
YYYY-MM-DD ISD: Azure configuration results identify public network access
enabled with IP and virtual network restrictions on the reviewed Cosmos DB
accounts.

Action Required: Application Team, please explain the architectural or
operational requirement for retaining public network access to these
database accounts.
Please provide a response in Technical Party POC Updates, column O.
```

**No ungrounded educated guesses:** For uncertain points, provide the most defensible high-level observation with the evidence source identified. Keep assumptions in separate internal notes, or request material missing facts through a precise Action Required when it belongs to the application team.
