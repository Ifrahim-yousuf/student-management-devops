variable "project_name" {
  description = "Prefix used for all resource names"
  type        = string
  default     = "student-mgmt"
}

variable "external_port" {
  description = "Port on the host machine to reach the app"
  type        = number
  default     = 8081
}