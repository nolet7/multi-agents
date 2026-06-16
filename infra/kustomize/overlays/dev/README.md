# Dev Kustomize Overlay

Render:

```bash
kubectl kustomize --enable-helm infra/kustomize/overlays/dev
```

Apply:

```bash
kubectl apply -k infra/kustomize/overlays/dev
```

Argo CD note: configure Kustomize with `--enable-helm` for this overlay.
