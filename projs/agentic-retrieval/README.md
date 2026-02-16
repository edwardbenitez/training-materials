# Terraform module — agentic-retrieval

Reusable Terraform module to provision ai search.

## Usage

## Inputs
- subscription_id(string): azure subscription id
- location(string): azure location where the resources will be created
- environment(string): short description of the environment [dev,acc,prd]
- tags(map): map of additional tags that needs to be added to the resources

## Outputs
- resource_group_id (string) — Resource group ID for the deployed service.
- ai_search_service_id (string) — AI Search resource ID for the deployed service.

## Requirements
- Terraform >= 1.9
- Providers: azurerm

## Deploying the cloud infra
- terraform init
- terraform plan -var-file="dev.tfvars" -out plan1
- terraform apply plan1