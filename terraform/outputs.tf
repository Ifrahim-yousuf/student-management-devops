output "app_url" {
  description = "URL to open the app"
  value       = "http://localhost:${var.external_port}"
}

output "container_name" {
  value = docker_container.app.name
}

output "network_name" {
  value = docker_network.app_net.name
}