terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

# Windows + Docker Desktop: connect via the named pipe
provider "docker" {
  host = "npipe:////./pipe/docker_engine"
}

# Resource 1: an isolated network
resource "docker_network" "app_net" {
  name = "${var.project_name}-net"
}

# Resource 2: the app image, built from your Dockerfile
resource "docker_image" "app" {
  name = "${var.project_name}:tf"
  build {
    context = "${path.module}/.."
  }
}

# Resource 3: a container running that image on that network
resource "docker_container" "app" {
  name  = "${var.project_name}-web"
  image = docker_image.app.image_id

  ports {
    internal = 5000
    external = var.external_port
  }

  networks_advanced {
    name = docker_network.app_net.name
  }
}