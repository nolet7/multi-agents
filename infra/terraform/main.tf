terraform {
  required_version = ">= 1.6.0"
}

provider "kubernetes" {
  config_path = var.kubeconfig_path
}

resource "kubernetes_namespace" "sre_copilot_prod" {
  metadata {
    name = "sre-copilot-prod"
    labels = {
      platform = "sre-copilot"
      environment = "prod"
    }
  }
}
