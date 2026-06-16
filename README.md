# SRE Copilot Multi-Agent MCP Platform

[![Platform](https://img.shields.io/badge/platform-Kubernetes-blue)](#)
[![GitOps](https://img.shields.io/badge/gitops-Argo%20CD-purple)](#)
[![Helm](https://img.shields.io/badge/package-Helm-blue)](#)
[![Kustomize](https://img.shields.io/badge/overlays-Kustomize-green)](#)
[![MCP](https://img.shields.io/badge/MCP-Gateway-green)](#)
[![Security](https://img.shields.io/badge/security-RBAC%20%7C%20Audit%20Logs%20%7C%20Approval%20Gates-red)](#)

## Overview

SRE Copilot is a real-world enterprise SRE platform for production-support teams responsible for business-critical applications.

The platform uses a multi-agent AI workflow and a governed Model Context Protocol, MCP, Gateway to assist with:

- Incident triage
- SLO/KPI analysis
- Sentry-to-GitHub debugging
- Kubernetes troubleshooting
- Argo CD deployment correlation
- ServiceNow enrichment
- RCA generation
- Executive reliability reporting
- Approval-gated remediation recommendations

All AI-to-tool communication is routed through the MCP Gateway. The gateway enforces RBAC, tool allow-listing, audit logging, secret redaction, action risk classification, approval gates, and policy regression controls.

---

## Real-World Production Scenario

The business operates customer-facing checkout, payment, and order APIs on Kubernetes. Deployments are managed with GitOps using Argo CD. Production support uses Prometheus, Grafana, Loki, Datadog, Dynatrace, Sentry, GitHub, and ServiceNow.

During a 500-error spike, the SRE Copilot:

1. Receives alert context.
2. Pulls Sentry stack trace and release metadata.
3. Maps the stack frame to a GitHub file and line.
4. Checks GitHub blame, recent commits, and pull requests.
5. Checks Kubernetes pod health and rollout state.
6. Checks Argo CD application revision and sync health.
7. Updates ServiceNow with evidence.
8. Recommends remediation with evidence.
9. Requires approval before rollback, restart, scale, config change, or closure.
10. Generates RCA timeline and corrective actions.

---


## Azure Cloud Deployment

This project includes a full Azure deployment guide and Azure-specific deployment artifacts.

### Azure Architecture and Setup Docs

- [Azure Deployment Guide](docs/azure/README.md)
- [Azure Architecture](docs/azure/azure-architecture.md)
- [Azure Services and Tooling Matrix](docs/azure/azure-services-and-tools.md)
- [Azure Setup Guide](docs/azure/azure-setup-guide.md)
- [Azure Security Design](docs/azure/azure-security-design.md)
- [Azure Operations Runbook](docs/azure/azure-operations-runbook.md)

### Azure Infrastructure and Deployment Files

- `infra/terraform/azure/` — Azure infrastructure Terraform scaffold
- `infra/helm/sre-copilot-platform/values-azure-prod.yaml` — Azure production Helm values
- `infra/kustomize/overlays/azure-prod/` — Azure production Kustomize overlay
- `gitops/argocd/applications/sre-copilot-azure-prod-helm.yaml` — Argo CD Helm deployment
- `gitops/argocd/applications/sre-copilot-azure-prod-kustomize.yaml` — Argo CD Kustomize deployment

### Azure Deployment Flow

```bash
./scripts/azure-prereqs.sh
./scripts/azure-terraform-apply.sh
./scripts/azure-aks-credentials.sh
./scripts/azure-build-push-images.sh
./scripts/azure-helm-deploy.sh
```

For GitOps:

```bash
./scripts/azure-gitops-bootstrap.sh
```

---

## Deployment Model

This repository supports three enterprise deployment paths:

### 1. Helm Deployment

Use Helm to install the full platform from the production-grade chart.

```bash
helm upgrade --install sre-copilot ./infra/helm/sre-copilot-platform \
  -n sre-copilot --create-namespace \
  -f ./infra/helm/sre-copilot-platform/values-prod.yaml
```

### 2. Kustomize Deployment

Use Kustomize overlays for environment-specific configuration.

```bash
kubectl apply -k infra/kustomize/overlays/dev
kubectl apply -k infra/kustomize/overlays/stage
kubectl apply -k infra/kustomize/overlays/prod
```

### 3. GitOps Deployment with Argo CD

Bootstrap the Argo CD app-of-apps pattern.

```bash
kubectl apply -f gitops/argocd/projects/sre-copilot-project.yaml
kubectl apply -f gitops/argocd/root-app.yaml
```

Argo CD then deploys the environment-specific applications using Helm and Kustomize sources.

---

## Project Structure

```text
sre-copilot-mcp-platform-enterprise-gitops/
├── apps/
│   ├── api-gateway/
│   ├── checkout-service/
│   └── copilot-ui/
├── agents/
│   └── orchestrator/
├── mcp-gateway/
├── mcp-servers/
│   ├── argocd-mcp/
│   ├── datadog-mcp/
│   ├── dynatrace-mcp/
│   ├── github-mcp/
│   ├── grafana-mcp/
│   ├── kubernetes-mcp/
│   ├── loki-mcp/
│   ├── prometheus-mcp/
│   ├── sentry-mcp/
│   └── servicenow-mcp/
├── infra/
│   ├── helm/
│   ├── kustomize/
│   └── terraform/
├── gitops/
│   └── argocd/
├── docs/
├── scripts/
└── tests/
```

---


## Tool Setup Guides

Each platform tool has a dedicated setup guide that explains what the tool does, why it is used, required configuration, exposed actions, and validation commands.

Start here:

- [Tool Setup Guide](docs/tools/README.md)
- [MCP Gateway Setup](docs/tools/mcp-gateway.md)
- [Sentry MCP Setup](docs/tools/sentry.md)
- [GitHub MCP Setup](docs/tools/github.md)
- [Kubernetes MCP Setup](docs/tools/kubernetes.md)
- [Argo CD MCP Setup](docs/tools/argocd.md)
- [ServiceNow MCP Setup](docs/tools/servicenow.md)
- [Prometheus MCP Setup](docs/tools/prometheus.md)
- [Grafana MCP Setup](docs/tools/grafana.md)
- [Loki MCP Setup](docs/tools/loki.md)
- [Datadog MCP Setup](docs/tools/datadog.md)
- [Dynatrace MCP Setup](docs/tools/dynatrace.md)
- [Helm Deployment Setup](docs/tools/helm.md)
- [Kustomize Overlay Setup](docs/tools/kustomize.md)
- [Argo CD GitOps Setup](docs/tools/argocd-gitops.md)

---

## Services

| Service | Port | Purpose |
|---|---:|---|
| copilot-ui | 3000 | SRE Copilot web interface |
| api-gateway | 8080 | Public API entry point |
| orchestrator | 8095 | Multi-agent workflow engine |
| mcp-gateway | 8090 | Governed MCP tool execution boundary |
| checkout-service | 8010 | Business-critical service used for incident scenario |
| sentry-mcp | 8110 | Sentry issue and stack trace integration |
| github-mcp | 8111 | GitHub file, blame, PR, and commit integration |
| kubernetes-mcp | 8112 | Kubernetes workload inspection |
| argocd-mcp | 8113 | GitOps deployment state and rollback review |
| servicenow-mcp | 8114 | ITSM incident enrichment |
| prometheus-mcp | 8115 | Metrics and SLO query integration |
| grafana-mcp | 8116 | Dashboard and alert lookup |
| loki-mcp | 8117 | Log search |
| datadog-mcp | 8118 | Datadog monitor, log, APM, and SLO lookup |
| dynatrace-mcp | 8119 | Dynatrace problem and topology lookup |

---

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

Open:

- Copilot UI: http://localhost:3000
- API Gateway: http://localhost:8080/docs
- MCP Gateway: http://localhost:8090/docs
- Orchestrator: http://localhost:8095/docs

Run a scenario:

```bash
./scripts/run-checkout-500-scenario.sh
```

---

## AI Safety Controls

| Risk | Control |
|---|---|
| Hallucinated recommendation | Evidence-required response policy |
| Prompt injection from logs/tickets | Treat retrieved content as untrusted |
| Unauthorized tool usage | MCP tool allow-listing |
| Production-impacting action | Approval gate required |
| Runaway automation | Step budgets, retry limits, and timeouts |
| Secret leakage | Output filtering and redaction |
| Behavior drift | Regression tests and staged GitOps promotion |
| Lack of accountability | Full audit trail |

---

## Release Gates

Release gates are enforced in CI and GitOps promotion:

- Unit tests
- Integration tests
- Security tests
- Secret scanning
- Container scan placeholder
- Helm lint
- Kustomize build
- MCP registry validation
- RBAC policy validation
- Approval-required action validation
- Prompt-injection guard validation
- Output redaction guard validation

---

## License

Internal enterprise project. License to be defined by the owning organization.
