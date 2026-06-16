# GitOps Deployment

```bash
kubectl apply -f gitops/argocd/projects/sre-copilot-project.yaml
kubectl apply -f gitops/argocd/root-app.yaml
```

The app-of-apps pattern deploys environment-specific Argo CD Applications from `gitops/argocd/applications`.
