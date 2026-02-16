variable "subscription_id" {
  description = "subscription id"
  type = string
}
variable "location" {
    type    = string
    default = "eastus"
}
variable "prefix" {
  type = string
  default = "agr"
}
variable "environment" {
  type = string
  default = "dev"
}
variable "tags" {
  description = "tags for resources"
  type = map(string)
  default = {
    workload_type = "ai"
  }
}