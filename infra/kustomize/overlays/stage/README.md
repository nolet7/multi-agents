# Stage Kustomize Overlay

Render:

```bash
kubectl kustomize --enable-helm infra/kustomize/overlays/stage
```

Apply:

```bash
kubectl apply -k infra/kustomize/overlays/stage
```

Argo CD note: configure Kustomize with `--enable-helm` for this overlay.
