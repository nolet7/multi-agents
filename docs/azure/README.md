# Azure Deployment Guide

This folder contains the Azure architecture and setup guide for deploying the SRE Copilot Multi-Agent MCP Platform on Microsoft Azure.

## Documents

- [Azure Architecture](./azure-architecture.md)
- [Azure Services and Tooling Matrix](./azure-services-and-tools.md)
- [Azure Setup Guide](./azure-setup-guide.md)
- [Azure Security Design](./azure-security-design.md)
- [Azure Operations Runbook](./azure-operations-runbook.md)

## Deployment Pattern

The recommended enterprise deployment pattern is:

```text
GitHub Repository
   |
   v
GitHub Actions with Azure OIDC
   |
   v
Azure Container Registry
   |
   v
AKS Private Cluster
   |
   v
Argo CD GitOps
   |
   +-- Helm chart deployment
   +-- Kustomize overlays for environment promotion
   |
   v
Azure Monitor + Log Analytics + App Insights + Managed Grafana
```

## Core Azure Services

- Azure Kubernetes Service
- Azure Container Registry
- Azure Key Vault
- Microsoft Entra ID
- Azure OpenAI / Azure AI Foundry
- Azure AI Search
- Azure PostgreSQL Flexible Server
- Azure Cache for Redis
- Azure Monitor
- Log Analytics Workspace
- Application Insights
- Azure Managed Grafana
- Application Gateway WAF
- Azure Service Bus
- Azure Storage Account
- Azure Private Link and Private DNS
- Azure NAT Gateway or Azure Firewall
