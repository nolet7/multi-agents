# Azure Terraform Scaffold

This Terraform module provisions the foundational Azure infrastructure for the SRE Copilot platform.

## Resources

- Resource Group
- Virtual Network
- AKS subnet
- Application Gateway subnet
- Private endpoint subnet
- Log Analytics Workspace
- Application Insights
- Azure Container Registry
- Azure Key Vault
- Azure Kubernetes Service
- ACR pull role assignment for AKS
- Storage Account

## Usage

```bash
cd infra/terraform/azure
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform plan -out tfplan
terraform apply tfplan
```

After provisioning:

```bash
az aks get-credentials -g rg-sre-copilot-prod -n aks-sre-copilot-prod
kubectl get nodes
```
