So, for GIMS, this CR is for the decommissioning of three non-production Windows Server 2019 virtual machines, along with their associated Azure resources.
ISD has identified a positive security impact, primarily due to the reduction of the application's attack surface and the expected resolution of Azure security configuration weaknesses associated with the resources being decommissioned.
We also confirmed with the application team that seven Windows Server 2022 replacement servers have already been provisioned, and their go-live is planned under a separate future CR.
So, ISD recommends conditional approval with two conditions.
The first is to notify the ISD Inventory POC once decommissioning has been completed.
And the second is to submit a separate CR for the go-live of the replacement servers, ensuring that onboarding to Splunk, Tenable Nessus, Microsoft Defender for Endpoint, and Tanium is completed prior to submitting that CR.
