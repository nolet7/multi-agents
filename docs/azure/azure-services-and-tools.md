# Azure Services and Tooling Matrix

## Azure Services Used

| Azure Service | Purpose in This Project | Setup Notes |
|---|---|---|
| Azure Kubernetes Service | Runs SRE Copilot, MCP Gateway, agents, MCP servers, and business workloads | Use managed identities, node pools, network policies, and private cluster for enterprise setup |
| Azure Container Registry | Stores container images for all platform services | Grant AKS pull access using managed identity |
| Microsoft Entra ID | SSO, RBAC, workload identity, and GitHub Actions OIDC federation | Create app registrations and federated credentials |
| Azure Key Vault | Stores API keys, tokens, certificates, and integration secrets | Access from AKS using Workload Identity and Secrets Store CSI Driver |
| Azure OpenAI / Azure AI Foundry | Provides LLM capability for Copilot reasoning and summaries | Use private endpoint and Entra ID where possible |
| Azure AI Search | Vector and keyword retrieval for RAG runbooks, RCA records, and SOPs | Use private endpoint and role-based access |
| Azure PostgreSQL Flexible Server | Stores incidents, RCA drafts, audit metadata, and knowledge indexes | Use private access and managed identity where possible |
| Azure Cache for Redis | Stores active incident context, short-term memory, and workflow state | Use private endpoint for production |
| Azure Storage Account | Stores RCA artifacts, prompt evaluation results, and long-term evidence bundles | Use private endpoint and lifecycle policies |
| Azure Monitor | Metrics, platform logs, alerts, and AKS monitoring | Connect AKS to Log Analytics |
| Log Analytics Workspace | Central log store for Azure Monitor and AKS logs | Used for audit and operations queries |
| Application Insights | Application telemetry for API Gateway, Orchestrator, and MCP Gateway | Instrument FastAPI/Node services |
| Azure Managed Grafana | Dashboards for SRE Copilot, AKS, app health, SLOs, and release metrics | Integrate with Azure Monitor and Prometheus |
| Application Gateway WAF | Public ingress with WAF protection | Use AGIC or Gateway API integration |
| Azure Service Bus | Optional event backbone for alert ingestion and async agent tasks | Use queues/topics for alert and workflow events |
| Azure Private DNS | Name resolution for private endpoints | Link zones to the platform VNet |
| Azure Firewall or NAT Gateway | Controlled outbound traffic | Use for egress control to SaaS tools |
| Azure Policy | Governance for AKS, Key Vault, public IPs, tags, and allowed SKUs | Enforce production controls |
| Microsoft Defender for Cloud | Security posture management and container security recommendations | Enable for subscription and AKS |

## External Services Integrated

| External Tool | Purpose |
|---|---|
| GitHub | Source control, PRs, commits, blame, CI/CD workflows |
| Sentry | Error tracking, stack traces, releases, suspect commits |
| ServiceNow | Incident, problem, change, and work-note management |
| Datadog | Enterprise observability, monitors, APM, logs, SLOs |
| Dynatrace | Problem detection, topology, service relationships, traces |
| Argo CD | GitOps deployment control and drift detection |

## Local Tools Required

| Tool | Purpose |
|---|---|
| Azure CLI | Create and manage Azure resources |
| Terraform | Provision Azure infrastructure |
| kubectl | Manage AKS workloads |
| Helm | Deploy the platform chart |
| Kustomize | Render environment overlays |
| Docker | Build local images |
| Git | Source control |
| GitHub CLI | Optional GitHub workflow and repo management |
| Argo CD CLI | Optional GitOps app inspection and sync |
| jq | Optional JSON parsing for scripts |
