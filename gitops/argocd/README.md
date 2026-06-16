# Argo CD GitOps

## App-of-Apps Bootstrap

```bash
kubectl apply -f gitops/argocd/projects/sre-copilot-project.yaml
kubectl apply -f gitops/argocd/root-app.yaml
```

## Deployment Options

This folder includes both Helm-based and Kustomize-based Argo CD Application definitions.

Use one standard per environment. Do not deploy both Helm and Kustomize applications into the same namespace unless intentionally testing.
