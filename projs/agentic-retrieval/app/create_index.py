from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    VectorSearch,
    VectorSearchProfile,
    HnswAlgorithmConfiguration,
    AzureOpenAIVectorizer,
    AzureOpenAIVectorizerParameters,
    SemanticSearch,
    SemanticConfiguration,
    SemanticPrioritizedFields,
    SemanticField,
)
from azure.search.documents.indexes import SearchIndexClient

import config as cf

credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(
    credential, "https://search.azure.com/.default"
)


# Create an index
azure_openai_token_provider = get_bearer_token_provider(
    credential, "https://cognitiveservices.azure.com/.default"
)
# Countries food Index
index = SearchIndex(
    name=cf.INDEX_NAME,
    fields=[
        SearchField(
            name="id",
            type="Edm.String",
            key=True,
            filterable=True,
            sortable=True,
            facetable=True,
        ),
        SearchField(
            name="content",
            type="Edm.String",
            filterable=False,
            sortable=False,
            facetable=False,
        ),
        SearchField(
            name="content_vector",
            type="Collection(Edm.Single)",
            stored=False,
            vector_search_dimensions=3072,
            vector_search_profile_name="hnsw_my_profile",
        ),
        SearchField(
            name="title",
            type="Edm.String",
            filterable=False,
            sortable=False,
            facetable=False,
        ),
        SearchField(
            name="source",
            type="Edm.String",
            filterable=False,
            sortable=False,
            facetable=False,
        ),
        SearchField(
            name="metadata",
            type="Edm.String",
            filterable=False,
            sortable=False,
            facetable=False,
        ),
    ],
    vector_search=VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="alg_my_name")],
        profiles=[
            VectorSearchProfile(
                name="hnsw_my_profile",
                algorithm_configuration_name="alg_my_name",
                vectorizer_name="azure_openai_text_3_large",
            )
        ],
        vectorizers=[
            AzureOpenAIVectorizer(
                vectorizer_name="azure_openai_text_3_large",
                parameters=AzureOpenAIVectorizerParameters(
                    resource_url=cf.AOAI_ENDPOINT,
                    deployment_name=cf.AOAI_EMBEDDING_DEPLOYMENT,
                    model_name=cf.AOAI_EMBEDDING_MODEL,
                ),
            )
        ],
    ),
    semantic_search=SemanticSearch(
        default_configuration_name="semantic_config",
        configurations=[
            SemanticConfiguration(
                name="semantic_config",
                prioritized_fields=SemanticPrioritizedFields(
                    title_field=SemanticField(field_name="title"),
                    keywords_fields=[],
                    content_fields=[SemanticField(field_name="content")],
                ),
            )
        ],
    ),
)

# food prices Index

index_food = SearchIndex(
    name=cf.INDEX_FOOD_NAME,
    fields=[
        SearchField(
            name="id",
            type="Edm.String",
            key=True,
            filterable=True,
            sortable=True,
            facetable=True,
        ),
        SearchField(
            name="content",
            type="Edm.String",
            filterable=False,
            sortable=False,
            facetable=False,
        ),
        SearchField(
            name="content_vector",
            type="Collection(Edm.Single)",
            stored=False,
            vector_search_dimensions=3072,
            vector_search_profile_name="hnsw_my_profile",
        ),
        SearchField(
            name="metadata",
            type="Edm.String",
            filterable=False,
            sortable=False,
            facetable=False,
        ),
    ],
    vector_search=VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="alg_my_name")],
        profiles=[
            VectorSearchProfile(
                name="hnsw_my_profile",
                algorithm_configuration_name="alg_my_name",
                vectorizer_name="azure_openai_text_3_large",
            )
        ],
        vectorizers=[
            AzureOpenAIVectorizer(
                vectorizer_name="azure_openai_text_3_large",
                parameters=AzureOpenAIVectorizerParameters(
                    resource_url=cf.AOAI_ENDPOINT,
                    deployment_name=cf.AOAI_EMBEDDING_DEPLOYMENT,
                    model_name=cf.AOAI_EMBEDDING_MODEL,
                ),
            )
        ],
    ),
    semantic_search=SemanticSearch(
        default_configuration_name="semantic_config",
        configurations=[
            SemanticConfiguration(
                name="semantic_config",
                prioritized_fields=SemanticPrioritizedFields(
                    keywords_fields=[],
                    content_fields=[SemanticField(field_name="content")],
                ),
            )
        ],
    ),
)


# ------
index_client = SearchIndexClient(endpoint=cf.SEARCH_ENDPOINT, credential=credential)
index_client.create_or_update_index(index)
print(f"Index '{cf.INDEX_NAME}' created or updated successfully.")
index_client.create_or_update_index(index_food)
print(f"Index '{cf.INDEX_FOOD_NAME}' created or updated successfully.")
