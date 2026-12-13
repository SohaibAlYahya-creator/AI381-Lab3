output "app_url" {
  value = "http://localhost:${var.host_port}"
}

output "network" {
  value = docker_network.lab.name
}

output "container_name" {
  value = docker_container.api.name
}
