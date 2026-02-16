from azure.identity import DefaultAzureCredential
from azure.search.documents.indexes.models import (
    SearchIndexKnowledgeSource,
    SearchIndexKnowledgeSourceParameters,
    SearchIndexFieldReference,
)
from azure.search.documents.indexes import SearchIndexClient
import config as cf

# Create a knowledge source
ks = SearchIndexKnowledgeSource(
    name=cf.KNOWLEDGE_SOURCE_NAME,
    description="Knowledge source for countries data",
    search_index_parameters=SearchIndexKnowledgeSourceParameters(
        search_index_name=cf.INDEX_NAME,
        source_data_fields=[
            SearchIndexFieldReference(name="id"),
            SearchIndexFieldReference(name="title"),
        ],
    ),
)
credential = DefaultAzureCredential()

index_client = SearchIndexClient(endpoint=cf.SEARCH_ENDPOINT, credential=credential)
index_client.create_or_update_knowledge_source(knowledge_source=ks)
print(f"Knowledge source '{cf.KNOWLEDGE_SOURCE_NAME}' created or updated successfully.")

###- food knowledge source
# Create a knowledge source
ks_food = SearchIndexKnowledgeSource(
    name=cf.KNOWLEDGE_FOOD_SOURCE_NAME,
    description="Knowledge source for food data",
    search_index_parameters=SearchIndexKnowledgeSourceParameters(
        search_index_name=cf.INDEX_FOOD_NAME,
        source_data_fields=[SearchIndexFieldReference(name="id")],
    ),
)

index_food_client = SearchIndexClient(
    endpoint=cf.SEARCH_ENDPOINT, credential=credential
)
index_food_client.create_or_update_knowledge_source(knowledge_source=ks_food)
print(
    f"Knowledge source '{cf.KNOWLEDGE_FOOD_SOURCE_NAME}' created or updated successfully."
)
