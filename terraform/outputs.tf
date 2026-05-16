output "namespace" {
  description = "Namespace where the content scanner secret is created."
  value       = var.namespace
}

output "kubernetes_secret_name" {
  description = "Name of the Kubernetes Secret that contains SCAN_API_KEY."
  value       = kubernetes_secret_v1.content_scanner_api_key.metadata[0].name
}

output "gcp_secret_resource" {
  description = "GCP Secret Manager resource read by Terraform."
  value       = "projects/${var.gcp_project_id}/secrets/${var.gcp_secret_id}/versions/${var.gcp_secret_version}"
}
