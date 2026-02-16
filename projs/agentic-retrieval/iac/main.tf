## == Create RG

resource "azurerm_resource_group" "rg" {
    name     = local.resource_group_name
    location = var.location
    tags = local.tags
}


## == AI Search Service

resource "azurerm_search_service" "ai_search" {
    name                = "${azurerm_resource_group.rg.name}-search"
    location            = azurerm_resource_group.rg.location
    resource_group_name = azurerm_resource_group.rg.name
    sku                 = local.ai_serch.sku
    replica_count       = local.ai_serch.replicas
    partition_count     = local.ai_serch.partitions
    semantic_search_sku = local.ai_serch.semantic_search_sku
    local_authentication_enabled = true
    authentication_failure_mode  = "http401WithBearerChallenge"
    identity {
        type = "SystemAssigned"
    }
    tags = local.tags
}


## == Assign permissions to the current user to manage the search service

resource "azurerm_role_assignment" "rbac-aisearch-user" {
  scope                = azurerm_search_service.ai_search.id
  role_definition_name = "Search Service Contributor"
  principal_id         = data.azurerm_client_config.current.object_id
}

resource "azurerm_role_assignment" "rbac-aisearch-indx-data" {
  scope                = azurerm_search_service.ai_search.id
  role_definition_name = "Search Index Data Contributor"
  principal_id         = data.azurerm_client_config.current.object_id
}