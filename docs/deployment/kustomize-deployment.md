# Kustomize Deployment

This project supports Kustomize overlays for dev, stage, and prod.

```bash
kubectl kustomize --enable-helm infra/kustomize/overlays/prod
kubectl apply -k infra/kustomize/overlays/prod
```

Argo CD must have Kustomize Helm support enabled when using overlays with `helmCharts`.
