output "container_names" {
  description = "List of container names discovered from .container.yaml files"
  value       = local.container_names
}

output "datalake_file_path" {
  description = "Path to the generated datalake YAML file"
  value       = local_file.datalake.filename
}
