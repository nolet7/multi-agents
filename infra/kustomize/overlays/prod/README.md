# Prod Kustomize Overlay

Render:

```bash
kubectl kustomize --enable-helm infra/kustomize/overlays/prod
```

Apply:

```bash
kubectl apply -k infra/kustomize/overlays/prod
```

Argo CD note: configure Kustomize with `--enable-helm` for this overlay.
