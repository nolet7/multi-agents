# Helm

## What This Tool Does

Packages and deploys the SRE Copilot platform as a reusable Kubernetes release.

## Why It Is Used in This Project

Provides standard enterprise installation, upgrades, rollbacks, environment-specific values, and repeatable deployment.

## Setup Steps

1. Install Helm 3.
2. Review `infra/helm/sre-copilot-platform/values.yaml`.
3. Set environment-specific values using `values-dev.yaml`, `values-stage.yaml`, or `values-prod.yaml`.
4. Run Helm lint and template before deployment.
5. Deploy using `scripts/helm-deploy.sh prod`.

## Required Configuration

- `KUBECONFIG`

## Tools / Actions Exposed

- `helm lint`
- `helm template`
- `helm upgrade --install`
- `helm rollback`

## Validation Commands

```bash
helm lint infra/helm/sre-copilot-platform
```
```bash
helm template sre-copilot infra/helm/sre-copilot-platform -f infra/helm/sre-copilot-platform/values-prod.yaml
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
