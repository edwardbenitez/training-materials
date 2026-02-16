locals {
  base_name           = "${var.prefix}-${var.environment}"
  resource_group_name = "${var.prefix}-${var.environment}-rg"
  tags = merge(var.tags, {
    environment = var.environment
    project     = "agentic-retrieval"
  })
  ai_serch = {
    name = "${local.base_name}-search"
    replicas = 1
    partitions = 1
    sku = "basic"
    semantic_search_sku = "standard"
  }
}
