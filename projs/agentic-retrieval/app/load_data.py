import os
from xml.dom.minidom import Document

from langchain_community.vectorstores.azuresearch import AzureSearch
from langchain_openai import AzureOpenAIEmbeddings, OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.document_loaders import UnstructuredMarkdownLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import config as cf

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai.lib.azure import AzureOpenAI, AsyncAzureOpenAI, AzureADTokenProvider, AsyncAzureADTokenProvider
load_dotenv()
from langchain_community.document_loaders.csv_loader import CSVLoader

#### INFO
####Example from https://docs.langchain.com/oss/python/integrations/vectorstores/azuresearch
####

# print(
#     f"""{os.environ.get("AZURE_DEPLOYMENT")}, {os.environ.get("AZURE_OAI_API_VER")},{os.environ.get("AZURE_OAI_ENDPOINT")},{os.environ.get("OAI_API_KEY")}"""
# )
# # Option 2: Use AzureOpenAIEmbeddings with an Azure account
scopes = "https://cognitiveservices.azure.com/.default"
token_provider: AzureADTokenProvider = get_bearer_token_provider(DefaultAzureCredential(), scopes)

credential = DefaultAzureCredential()
token_provider_aisearch = get_bearer_token_provider(
    credential, "https://search.azure.com/.default"
)

embeddings: AzureOpenAIEmbeddings = AzureOpenAIEmbeddings(
    azure_deployment=cf.AOAI_EMBEDDING_DEPLOYMENT,
    openai_api_version=cf.AOAI_API_VER,
    azure_endpoint=cf.AOAI_ENDPOINT,
    azure_ad_token_provider=token_provider,  # noqa: F821
)
# ## Vector store
# index_name: str = cf.INDEX_NAME
# vector_store: AzureSearch = AzureSearch(
#     azure_search_endpoint=os.environ.get("VECTOR_STORE_ADDRESS"),
#     azure_search_key=os.environ.get("VECTOR_STORE_PASSWORD"),
#     index_name=index_name,
#     embedding_function=embeddings.embed_query,
# )


# # Specify additional properties for the Azure client such as the following https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/core/azure-core/README.md#configurations
vector_store: AzureSearch = AzureSearch(
    azure_search_endpoint=cf.SEARCH_ENDPOINT,
    #azure_search_key=os.environ.get("VECTOR_STORE_PASSWORD"),
    index_name=cf.INDEX_NAME,
    embedding_function=embeddings.embed_query,
    # Configure max retries for the Azure client
    additional_search_client_options={"retry_total": 4},
    azure_search_key=None
)
vector_food_store: AzureSearch = AzureSearch(
    azure_search_endpoint=cf.SEARCH_ENDPOINT,
    #azure_search_key=os.environ.get("VECTOR_STORE_PASSWORD"),
    index_name=cf.INDEX_FOOD_NAME,
    embedding_function=embeddings.embed_query,
    # Configure max retries for the Azure client
    additional_search_client_options={"retry_total": 4},
    azure_search_key=None
)


# loader = TextLoader("./documents/base-knowledge.md", encoding="utf-8")
# load file into memory
loader = UnstructuredMarkdownLoader(cf.MD_FILES_PATH, mode="elements")

documents = loader.load()
##print(f"document ONE: {documents[2]}")

# CSV Loader
loader:CSVLoader = CSVLoader(file_path=cf.CSV_FILES_PATH)

data = loader.load()

# # create splitter
# pharagraph_spliter_text_splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1500,
#     chunk_overlap=200,
#     separators=["\n\n"]
# )
# # split file
# split_sentences = pharagraph_spliter_text_splitter.split_documents(documents)
# docs = split_sentences.split_documents(documents)

# # save file
vector_store.add_documents(documents=documents)
vector_food_store.add_documents(documents=data)