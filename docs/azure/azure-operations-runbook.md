# Azure Operations Runbook

## Check AKS Health

```bash
az aks show -g $RG -n $AKS_NAME --query powerState
kubectl get nodes
kubectl get pods -A
```

## Check SRE Copilot

```bash
kubectl get pods -n sre-copilot-prod
kubectl logs -n sre-copilot-prod deploy/sre-copilot-api-gateway --tail=100
kubectl logs -n sre-copilot-prod deploy/sre-copilot-mcp-gateway --tail=100
```

## Check GitOps State

```bash
kubectl get applications -n argocd
argocd app get sre-copilot-azure-prod-helm
```

## Check Key Vault Access

```bash
az keyvault secret list --vault-name $KV_NAME
kubectl describe pod -n sre-copilot-prod -l app.kubernetes.io/component=mcp-gateway
```

## Check Observability

```bash
az monitor log-analytics workspace show -g $RG -n law-sre-copilot-prod
kubectl get servicemonitor -A
```

## Incident Scenario

```bash
./scripts/run-checkout-500-scenario.sh
```

## Rollback

Rollback must be approved.

```bash
argocd app rollback sre-copilot-azure-prod-helm <REVISION>
```

or

```bash
helm rollback sre-copilot <REVISION> -n sre-copilot-prod
```
