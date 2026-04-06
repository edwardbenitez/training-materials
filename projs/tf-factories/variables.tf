variable "apps" {
  description = "Path to the folder containing .container.yaml files"
  type        = string
}

variable "datalake_name" {
  description = "Name of the datalake to reference in the output file"
  type        = string
}
