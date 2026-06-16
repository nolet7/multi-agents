variable "location" {
  type        = string
  description = "Azure region"
  default     = "eastus"
}

variable "environment" {
  type        = string
  description = "Environment name"
  default     = "prod"
}

variable "project" {
  type        = string
  description = "Project name"
  default     = "sre-copilot"
}

variable "resource_group_name" {
  type        = string
  description = "Resource group name"
  default     = "rg-sre-copilot-prod"
}

variable "acr_name" {
  type        = string
  description = "Globally unique Azure Container Registry name"
}

variable "key_vault_name" {
  type        = string
  description = "Globally unique Azure Key Vault name"
}
