output "namespace" {
  value = kubernetes_namespace.sre_copilot_prod.metadata[0].name
}
