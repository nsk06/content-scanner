provider "google" {
  project = var.gcp_project_id
}

provider "kubernetes" {
  config_path    = var.kubeconfig_path
  config_context = var.kube_context
}

data "google_secret_manager_secret_version" "scan_api_key" {
  project = var.gcp_project_id
  secret  = var.gcp_secret_id
  version = var.gcp_secret_version
}

resource "kubernetes_namespace_v1" "sandbox" {
  count = var.create_namespace ? 1 : 0

  metadata {
    name   = var.namespace
    labels = var.common_labels
  }
}

resource "kubernetes_secret_v1" "content_scanner_api_key" {
  metadata {
    name      = var.kubernetes_secret_name
    namespace = var.namespace
    labels    = var.common_labels
  }

  type = "Opaque"

  data = {
    SCAN_API_KEY = data.google_secret_manager_secret_version.scan_api_key.secret_data
  }

  depends_on = [kubernetes_namespace_v1.sandbox]
}
