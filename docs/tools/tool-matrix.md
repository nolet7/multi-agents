# Tool Matrix

| Tool | Category | Purpose | Risk Level | Approval Required |
|---|---|---|---|---|
| MCP Gateway | Control Plane | Governs all AI-to-tool execution | High | For production-impacting actions |
| Sentry MCP | Error Tracking | Retrieves stack traces and release metadata | Read-only | No |
| GitHub MCP | Source Control | Maps errors to code, blame, commits, and PRs | Read-only by default | Yes for write actions |
| Kubernetes MCP | Runtime Platform | Reads pod health, events, logs, and deployments | Read-only by default | Yes for restart/scale |
| Argo CD MCP | GitOps | Reads sync status and rollout history | Read-only by default | Yes for rollback |
| ServiceNow MCP | ITSM | Updates incidents and work notes | Controlled write | Yes for closure |
| Prometheus MCP | Metrics | Queries service metrics and SLO signals | Read-only | No |
| Grafana MCP | Dashboards | Finds dashboards and alerts | Read-only | No |
| Loki MCP | Logs | Searches application logs | Read-only | No |
| Datadog MCP | Observability/APM | Reads monitors, logs, traces, and SLOs | Read-only | No |
| Dynatrace MCP | Observability/APM | Reads problems, topology, metrics, traces | Read-only | No |
| Helm | Deployment | Packages and installs the platform | Deployment | Change approval per environment |
| Kustomize | Deployment | Manages environment overlays | Deployment | Change approval per environment |
| Argo CD GitOps | Deployment | Reconciles cluster state from Git | Deployment | Promotion approval for prod |
