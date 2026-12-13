locals {
  labels = {
    owner  = var.owner
    course = "AI381"
    lab    = "lab4"
  }
}

resource "docker_network" "lab" {
  name = "net-${var.prefix}"

  dynamic "labels" {
    for_each = local.labels
    content {
      label = labels.key
      value = labels.value
    }
  }
}

resource "docker_image" "api" {
  name         = "${var.image}:${var.image_tag}"
  keep_locally = true
}

resource "docker_container" "api" {
  name        = "api-${var.prefix}"
  image       = docker_image.api.image_id
  restart     = "unless-stopped"
  memory      = var.memory_mb
  memory_swap = var.memory_mb

  ports {
    internal = var.container_port
    external = var.host_port
  }

  networks_advanced {
    name = docker_network.lab.name
  }

  healthcheck {
    test         = ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:${var.container_port}${var.health_path}')"]
    interval     = "30s"
    timeout      = "10s"
    retries      = 3
    start_period = "20s"
  }

  dynamic "labels" {
    for_each = local.labels
    content {
      label = labels.key
      value = labels.value
    }
  }
}
