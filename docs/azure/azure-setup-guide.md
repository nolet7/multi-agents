# Azure Setup Guide

## 1. Prerequisites

Install the following tools on your workstation or build agent:

```bash
az version
terraform version
kubectl version --client
helm version
docker version
git --version
```

Login to Azure:

```bash
az login
az account set --subscription "<SUBSCRIPTION_ID>"
```

Set common variables:

```bash
export LOCATION=eastus
export ENVIRONMENT=prod
export PROJECT=sre-copilot
export RG=rg-${PROJECT}-${ENVIRONMENT}
export AKS_NAME=aks-${PROJECT}-${ENVIRONMENT}
export ACR_NAME=<globally_unique_acr_name>
export KV_NAME=<globally_unique_keyvault_name>
```

## 2. Provision Azure Infrastructure with Terraform

```bash
cd infra/terraform/azure
terraform init
terraform plan -out tfplan
terraform apply tfplan
```

Terraform provisions:

- Resource group
- Virtual network and subnets
- Log Analytics Workspace
- Application Insights
- Azure Container Registry
- Azure Key Vault
- Azure Kubernetes Service
- Azure PostgreSQL Flexible Server placeholder
- Azure Cache for Redis placeholder
- Storage Account
- Azure AI Search placeholder
- Role assignments for AKS image pull

## 3. Connect to AKS

```bash
az aks get-credentials   --resource-group $RG   --name $AKS_NAME   --overwrite-existing

kubectl get nodes
```

## 4. Build and Push Images to ACR

```bash
az acr login --name $ACR_NAME

docker build -t $ACR_NAME.azurecr.io/sre-copilot/api-gateway:latest apps/api-gateway
docker build -t $ACR_NAME.azurecr.io/sre-copilot/orchestrator:latest agents/orchestrator
docker build -t $ACR_NAME.azurecr.io/sre-copilot/mcp-gateway:latest mcp-gateway
docker build -t $ACR_NAME.azurecr.io/sre-copilot/copilot-ui:latest apps/copilot-ui
docker build -t $ACR_NAME.azurecr.io/sre-copilot/checkout-service:latest apps/checkout-service

docker push $ACR_NAME.azurecr.io/sre-copilot/api-gateway:latest
docker push $ACR_NAME.azurecr.io/sre-copilot/orchestrator:latest
docker push $ACR_NAME.azurecr.io/sre-copilot/mcp-gateway:latest
docker push $ACR_NAME.azurecr.io/sre-copilot/copilot-ui:latest
docker push $ACR_NAME.azurecr.io/sre-copilot/checkout-service:latest
```

For MCP servers:

```bash
for svc in sentry-mcp github-mcp kubernetes-mcp argocd-mcp servicenow-mcp prometheus-mcp grafana-mcp loki-mcp datadog-mcp dynatrace-mcp; do
  docker build -t $ACR_NAME.azurecr.io/sre-copilot/$svc:latest mcp-servers/$svc
  docker push $ACR_NAME.azurecr.io/sre-copilot/$svc:latest
done
```

## 5. Store Secrets in Azure Key Vault

```bash
az keyvault secret set --vault-name $KV_NAME --name sentry-auth-token --value "<SENTRY_TOKEN>"
az keyvault secret set --vault-name $KV_NAME --name github-token --value "<GITHUB_TOKEN>"
az keyvault secret set --vault-name $KV_NAME --name servicenow-password --value "<SERVICENOW_PASSWORD>"
az keyvault secret set --vault-name $KV_NAME --name datadog-api-key --value "<DATADOG_API_KEY>"
az keyvault secret set --vault-name $KV_NAME --name dynatrace-api-token --value "<DYNATRACE_TOKEN>"
```

## 6. Deploy with Helm

```bash
helm upgrade --install sre-copilot ./infra/helm/sre-copilot-platform   -n sre-copilot-prod --create-namespace   -f ./infra/helm/sre-copilot-platform/values-azure-prod.yaml   --set global.imageRegistry="$ACR_NAME.azurecr.io/"
```

## 7. Deploy with Kustomize

```bash
kubectl apply -k infra/kustomize/overlays/azure-prod
```

## 8. Deploy with Argo CD GitOps

Install Argo CD if it is not already installed:

```bash
kubectl create namespace argocd || true
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
```

Bootstrap the GitOps project:

```bash
kubectl apply -f gitops/argocd/projects/sre-copilot-project.yaml
kubectl apply -f gitops/argocd/applications/sre-copilot-azure-prod-helm.yaml
```

## 9. Validate Deployment

```bash
kubectl get pods -n sre-copilot-prod
kubectl get svc -n sre-copilot-prod
kubectl get ingress -n sre-copilot-prod
```

Port-forward for validation:

```bash
kubectl port-forward svc/sre-copilot-api-gateway 8080:8080 -n sre-copilot-prod
curl http://localhost:8080/health
```

Run incident scenario:

```bash
./scripts/run-checkout-500-scenario.sh
```

## 10. Production Hardening Checklist

- Enable private AKS cluster.
- Enable Azure Policy for AKS.
- Enable Microsoft Defender for Cloud.
- Use Azure Key Vault with Workload Identity.
- Use private endpoints for Key Vault, ACR, PostgreSQL, Storage, Azure OpenAI, and AI Search.
- Restrict outbound traffic using Azure Firewall or NAT Gateway.
- Use Application Gateway WAF for ingress.
- Enable Log Analytics and Application Insights.
- Enable backup for PostgreSQL.
- Use GitHub Actions OIDC instead of long-lived Azure credentials.
- Require approval for prod GitOps promotion.
- Enable Argo CD RBAC and SSO.
- Validate Helm and Kustomize in CI before sync.
