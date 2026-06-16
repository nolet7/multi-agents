# Helm Deployment

```bash
helm lint infra/helm/sre-copilot-platform

helm upgrade --install sre-copilot infra/helm/sre-copilot-platform \
  -n sre-copilot-prod --create-namespace \
  -f infra/helm/sre-copilot-platform/values-prod.yaml
```
