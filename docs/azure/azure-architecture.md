# Azure Architecture

## Target Architecture

```text
Users / SRE Team / On-Call Engineers
        |
        v
Microsoft Entra ID SSO
        |
        v
Azure Application Gateway WAF
        |
        v
AKS Ingress Controller
        |
        v
SRE Copilot UI
        |
        v
API Gateway
        |
        v
LangGraph Orchestrator
        |
        v
MCP Gateway
        |
        +-- Sentry MCP              -> Sentry SaaS
        +-- GitHub MCP              -> GitHub Enterprise / GitHub.com
        +-- Kubernetes MCP          -> AKS API
        +-- Argo CD MCP             -> Argo CD on AKS
        +-- ServiceNow MCP          -> ServiceNow SaaS
        +-- Prometheus MCP          -> Azure Monitor Managed Prometheus or self-managed Prometheus
        +-- Grafana MCP             -> Azure Managed Grafana
        +-- Loki MCP                -> Loki or Azure Monitor Logs
        +-- Datadog MCP             -> Datadog SaaS
        +-- Dynatrace MCP           -> Dynatrace SaaS
        |
        v
Azure Platform Services
        |
        +-- Azure OpenAI / Azure AI Foundry
        +-- Azure AI Search
        +-- Azure PostgreSQL Flexible Server
        +-- Azure Cache for Redis
        +-- Azure Key Vault
        +-- Azure Storage Account
        +-- Azure Service Bus
        +-- Log Analytics Workspace
        +-- Application Insights
```

## Network Architecture

```text
Azure Virtual Network
├── aks-system-subnet
│   └── AKS node pools
├── appgw-subnet
│   └── Application Gateway WAF
├── private-endpoints-subnet
│   ├── Key Vault private endpoint
│   ├── ACR private endpoint
│   ├── PostgreSQL private endpoint
│   ├── Storage private endpoint
│   ├── Azure OpenAI private endpoint
│   └── Azure AI Search private endpoint
└── egress-subnet
    └── NAT Gateway or Azure Firewall
```

## Runtime Architecture on AKS

```text
sre-copilot-prod namespace
├── copilot-ui
├── api-gateway
├── orchestrator
├── mcp-gateway
├── sentry-mcp
├── github-mcp
├── kubernetes-mcp
├── argocd-mcp
├── servicenow-mcp
├── prometheus-mcp
├── grafana-mcp
├── loki-mcp
├── datadog-mcp
└── dynatrace-mcp

argocd namespace
└── Argo CD controllers, server, repo-server, application-controller

observability namespace
├── managed/prometheus agent or kube-prometheus-stack
├── OpenTelemetry Collector
└── log collectors
```

## Data Flow for 500-Error Incident

1. Azure Monitor, Sentry, Datadog, Dynatrace, or Prometheus detects error spike.
2. Alert is routed to the API Gateway or event ingestion endpoint.
3. Orchestrator creates incident context.
4. Sentry MCP pulls stack trace and release metadata.
5. GitHub MCP maps stack frame to file, line, commit, and PR.
6. Kubernetes MCP checks AKS workload health.
7. Argo CD MCP checks deployed revision and sync health.
8. Prometheus/Grafana/Loki MCPs collect metrics, dashboard, and log evidence.
9. ServiceNow MCP updates incident work notes.
10. MCP Gateway blocks rollback until approval is received.
11. RCA draft is generated and stored in PostgreSQL and Blob Storage.
