# Argo CD MCP Server

## What This Tool Does

Reads Argo CD application sync state, health status, deployment revision, rollout history, and rollback options.

## Why It Is Used in This Project

Correlates incidents with GitOps changes and helps determine whether a rollback is justified.

## Setup Steps

1. Create an Argo CD account or token for read-only application inspection.
2. Limit access to required Argo CD projects and applications.
3. Set Argo CD server URL and token as secrets.
4. Register `argocd_get_app_status` as read-only.
5. Register rollback tools as production-impacting actions requiring approval.

## Required Configuration

- `ARGOCD_SERVER`
- `ARGOCD_AUTH_TOKEN`

## Tools / Actions Exposed

- `argocd_get_app_status`
- `argocd_get_rollout_history`
- `argocd_rollback_app`

## Validation Commands

```bash
argocd app get checkout-api
```
```bash
curl http://localhost:8113/health
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
