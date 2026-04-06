locals {
  # Find all .container.yaml files in the given apps path
  container_files = fileset(var.apps, "**/*.container.yaml")

  # Parse each YAML file and extract its contents
  containers = [
    for f in local.container_files :
    yamldecode(file("${var.apps}/${f}"))
  ]

  # Extract just the container-name from each parsed YAML
  container_names = [
    for c in local.containers : c["container-name"]
  ]

  # Build the final YAML content for the datalake file
  datalake_yaml = yamlencode({
    datalake  = var.datalake_name
    containers = local.container_names
  })
}

# Write the resulting datalake YAML file
resource "local_file" "datalake" {
  filename        = "${path.module}/demo/datalake.yaml"
  content         = local.datalake_yaml
  file_permission = "0644"
}
