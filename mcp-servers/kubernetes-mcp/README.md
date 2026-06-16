# Kubernetes MCP Server

## What This Tool Does

Reads Kubernetes pod health, deployments, events, logs, restarts, readiness status, rollout state, and resource pressure.

## Why It Is Used in This Project

Identifies whether an incident is caused by workload failures, pod restarts, deployment issues, or cluster/runtime problems.

## Setup Steps

1. Create a Kubernetes ServiceAccount for the MCP server.
2. Bind read-only RBAC permissions for pods, deployments, events, replicasets, and logs.
3. Deploy `kubernetes-mcp` into the SRE Copilot namespace.
4. Mount in-cluster ServiceAccount credentials automatically.
5. Register Kubernetes read-only tools in the MCP Gateway.
6. Keep restart, scale, and delete actions approval-gated.

## Required Configuration

- `KUBERNETES_SERVICE_HOST`
- `KUBERNETES_SERVICE_PORT`

## Tools / Actions Exposed

- `k8s_get_pod_health`
- `k8s_get_events`
- `k8s_get_logs`
- `k8s_restart_deployment`
- `k8s_scale_deployment`

## Validation Commands

```bash
kubectl auth can-i get pods --as=system:serviceaccount:sre-copilot-prod:sre-copilot
```
```bash
curl http://localhost:8112/health
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
