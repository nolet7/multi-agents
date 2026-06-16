# Kustomize

## What This Tool Does

Manages Kubernetes environment overlays for dev, stage, and prod without duplicating manifests.

## Why It Is Used in This Project

Allows environment-specific changes while keeping a common base and GitOps-friendly structure.

## Setup Steps

1. Use the overlays in `infra/kustomize/overlays/`.
2. Render dev, stage, or prod with kubectl kustomize.
3. Use `--enable-helm` when rendering overlays that consume the Helm chart.
4. Apply overlays directly or through Argo CD.

## Required Configuration

- `KUBECONFIG`

## Tools / Actions Exposed

- `kubectl kustomize`
- `kubectl apply -k`

## Validation Commands

```bash
kubectl kustomize --enable-helm infra/kustomize/overlays/prod
```
```bash
kubectl apply -k infra/kustomize/overlays/prod
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
