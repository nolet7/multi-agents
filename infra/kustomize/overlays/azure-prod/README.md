# Azure Production Kustomize Overlay

Render:

```bash
kubectl kustomize --enable-helm infra/kustomize/overlays/azure-prod
```

Apply:

```bash
kubectl apply -k infra/kustomize/overlays/azure-prod
```

This overlay consumes the Helm chart with `values-azure-prod.yaml`.
