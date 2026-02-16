import asyncio
import json
from typing import Any

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain_openai import AzureChatOpenAI
from langgraph.graph import START, StateGraph
from langgraph.prebuilt import create_react_agent
from langgraph.types import StreamWriter
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client
from openai.lib.azure import AzureOpenAI, AsyncAzureOpenAI, AzureADTokenProvider, AsyncAzureADTokenProvider

import requests

import config as cf

mcp_endpoint = f"{cf.SEARCH_ENDPOINT}/knowledgebases/{cf.KNOWLEDGE_BASE_NAME}/retrieve?api-version=2025-11-01-preview"
print(f"MCP Endpoint: {mcp_endpoint}")

async def get_mcp_tools(ad_token: str,url) -> list[dict[str, Any]]:
    """
    Retrieve available tools from the MCP endpoint using Microsoft AD token.
    
    Args:
        ad_token: Azure AD access token for authentication
        
    Returns:
        List of tool definitions from the MCP server
    """
    headers = {
        "Authorization": f"Bearer {ad_token}",
        "Content-Type": "application/json",
    }
    
    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
        tools_data = response.json()
        return tools_data.get("tools", [])
    except requests.exceptions.RequestException as e:
        print(f"Error retrieving MCP tools: {e}")
        return []


def create_llm_tools_from_mcp(mcp_tools: list[dict[str, Any]], ad_token: str) -> list:
    """
    Convert MCP tools into LangChain tool format.
    
    Args:
        mcp_tools: List of tools from MCP endpoint
        ad_token: Azure AD access token for tool execution
        
    Returns:
        List of LangChain-compatible tools
    """
    from langchain.tools import tool
    
    tools = []
    
    for mcp_tool in mcp_tools:
        tool_name = mcp_tool["name"]
        tool_description = mcp_tool["description"]
        
        def create_tool_function(name, description, token):
            @tool
            def mcp_tool_wrapper(input_data: str) -> str:
                """Wrapper to call MCP tool via HTTP endpoint."""
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {token}",
                    
                }
                print("Invoking MCP tool with input:", input_data)
                payload = json.dumps({
                            "messages": [
                                {
                                "role": "user",
                                "content": [
                                    {
                                    "type": "text",
                                    "text": f"{input_data}"
                                    }
                                ]
                                }
                            ],
                            "retrievalReasoningEffort": {
                                "kind": "medium"
                            },
                            "outputMode": "answerSynthesis",
                            "maxRuntimeInSeconds": 30,
                            "maxOutputSize": 6000
                            })
                print("Invoking MCP tool with JSON:", payload)
                try:
                    url = "https://agr-dev-rg-search.search.windows.net/knowledgebases/food-countries-food-knowledge-base/retrieve?api-version=2025-11-01-preview"
                    response = requests.request("POST", url, headers=headers, data=payload,timeout=30)
                    response.raise_for_status()
                    return response.json()["response"][0]["content"][0]["text"]
                except requests.exceptions.RequestException as e:
                    return f"error: {str(e)}"
            
            mcp_tool_wrapper.name = name
            mcp_tool_wrapper.description = description
            return mcp_tool_wrapper
        
        tool_func = create_tool_function(tool_name, tool_description, ad_token)
        tools.append(tool_func)
    
    return tools


async def create_langraph_agent():
    """
    Create and configure a LangGraph agent with MCP integration using Microsoft AD authentication.
    
    Returns:
        Compiled LangGraph agent
    """
    # Get Azure AD token using DefaultAzureCredential
    credential = DefaultAzureCredential()
    ad_token = credential.get_token("https://search.azure.com/.default").token
    
    scopes = "https://cognitiveservices.azure.com/.default"
    token_provider: AzureADTokenProvider = get_bearer_token_provider(DefaultAzureCredential(), scopes)

    # Initialize Azure OpenAI LLM
    llm = AzureChatOpenAI(
        deployment_name=cf.AOAI_GPT_DEPLOYMENT,
        model_name=cf.AOAI_GPT_MODEL,
        api_version=cf.AOAI_API_VER,
        azure_endpoint=cf.AOAI_ENDPOINT,
        azure_ad_token_provider=token_provider
    )
    
    # Retrieve tools from MCP endpoint
    mcp_tools = list([{"name": "get_country_info", "description": "Get information about a country and its food based on the knowledge base."}])
    print(f"Retrieved {len(mcp_tools)} tools from MCP endpoint")
    
    # Convert MCP tools to LangChain format
    print(ad_token)
    tools = create_llm_tools_from_mcp(mcp_tools, ad_token)

    
    # Create the React agent with LangGraph
    agent = create_react_agent(llm, tools)
    
    return agent


async def run_agent(query: str):
    """
    Run the LangGraph agent with a user query.
    
    Args:
        query: User input query for the agent
    """
    agent = await create_langraph_agent()
    
    # Prepare input for the agent
    input_data = {"messages": [
        {"role": "system", "content": "You are an assistant for answering questions about countries and food based on the provided tools."},
        {"role": "user", "content": query}]}
    
    # Run the agent
    result = agent.invoke(input_data)
    
    return result


if __name__ == "__main__":
    # Example usage
    query = "belgium chocolate price?"
    
    result = asyncio.run(run_agent(query))
    print("Agent Response:")
    print(json.dumps(result, indent=2, default=str))
