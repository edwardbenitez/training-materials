from azure.identity import DefaultAzureCredential
from azure.search.documents.indexes.models import (
    AzureOpenAIVectorizerParameters,
    KnowledgeBase,
    KnowledgeBaseAzureOpenAIModel,
    KnowledgeSourceReference,
    KnowledgeRetrievalOutputMode,
    KnowledgeRetrievalMediumReasoningEffort,
)
from azure.search.documents.indexes import SearchIndexClient

import config as cf

credential = DefaultAzureCredential()
# Create a knowledge base
aoai_params = AzureOpenAIVectorizerParameters(
    resource_url=cf.AOAI_ENDPOINT,
    deployment_name=cf.AOAI_GPT_DEPLOYMENT,
    model_name=cf.AOAI_GPT_MODEL,
)

knowledge_base = KnowledgeBase(
    name=cf.KNOWLEDGE_BASE_NAME,
    description="Knowledge base for countries and food data",
    models=[KnowledgeBaseAzureOpenAIModel(azure_open_ai_parameters=aoai_params)],
    knowledge_sources=[
        KnowledgeSourceReference(
            name=cf.KNOWLEDGE_FOOD_SOURCE_NAME,
        ),
        KnowledgeSourceReference(
            name=cf.KNOWLEDGE_SOURCE_NAME,
        ),
    ],
    retrieval_reasoning_effort=KnowledgeRetrievalMediumReasoningEffort(),
    output_mode=KnowledgeRetrievalOutputMode.ANSWER_SYNTHESIS,
    answer_instructions="Provide a one sentence concise and informative answer based on the retrieved documents.",
)

index_client = SearchIndexClient(endpoint=cf.SEARCH_ENDPOINT, credential=credential)
index_client.create_or_update_knowledge_base(knowledge_base)
print(f"Knowledge base '{cf.KNOWLEDGE_BASE_NAME}' created or updated successfully.")
