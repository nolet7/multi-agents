# Argo CD GitOps

## What This Tool Does

Continuously deploys the platform from Git using Argo CD Applications and the app-of-apps pattern.

## Why It Is Used in This Project

Ensures production state is declared in Git, reviewed through pull requests, and automatically reconciled by Argo CD.

## Setup Steps

1. Install Argo CD in the cluster.
2. Apply `gitops/argocd/projects/sre-copilot-project.yaml`.
3. Apply `gitops/argocd/root-app.yaml`.
4. Point repoURL values to the real GitHub repository.
5. Use either Helm-based or Kustomize-based Applications per environment.
6. Do not deploy both Helm and Kustomize apps into the same namespace unless intentionally testing.

## Required Configuration

- `ARGOCD_SERVER`
- `ARGOCD_AUTH_TOKEN`

## Tools / Actions Exposed

- `Application`
- `AppProject`
- `app-of-apps`
- `automated sync`
- `self-heal`

## Validation Commands

```bash
kubectl get applications -n argocd
```
```bash
argocd app get sre-copilot-prod-helm
```
```bash
argocd app sync sre-copilot-prod-helm
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
