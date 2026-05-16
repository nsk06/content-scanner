variable "gcp_project_id" {
  description = "GCP project that owns the Secret Manager secret."
  type        = string
  default     = "agentplatform-prod"
}

variable "gcp_secret_id" {
  description = "Secret Manager secret ID that stores the scanner API key."
  type        = string
  default     = "content-scanner-api-key"
}

variable "gcp_secret_version" {
  description = "Secret Manager version to read."
  type        = string
  default     = "latest"
}

variable "namespace" {
  description = "Kubernetes namespace where the scanner and its secret are deployed."
  type        = string
  default     = "sandbox-namespace"
}

variable "create_namespace" {
  description = "Whether Terraform should create the namespace for the interview/demo cluster."
  type        = bool
  default     = false
}

variable "kubernetes_secret_name" {
  description = "Name of the Kubernetes Secret consumed by the content-scanner Deployment."
  type        = string
  default     = "content-scanner-api-key"
}

variable "kubeconfig_path" {
  description = "Optional kubeconfig path. Leave null to use the provider default."
  type        = string
  default     = null
}

variable "kube_context" {
  description = "Optional kubeconfig context. Leave null to use the current context."
  type        = string
  default     = null
}

variable "common_labels" {
  description = "Labels applied to Terraform-managed Kubernetes resources."
  type        = map(string)
  default = {
    "app.kubernetes.io/name"       = "content-scanner"
    "app.kubernetes.io/component"  = "security"
    "app.kubernetes.io/managed-by" = "terraform"
  }
}
