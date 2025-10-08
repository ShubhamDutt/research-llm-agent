"""Setup Composio tools for the research agent."""

from composio_langchain import ComposioToolSet, Action, App
from typing import List
import os


def setup_composio_tools() -> List:
    """
    Initialize and return Composio tools for research.
    
    Returns:
        List of Composio tools for the agent
    """
    toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))
    
    # Get tools for web search and Google Docs
    tools = toolset.get_tools(
        actions=[
            # Search tools
            Action.SERPAPI_SEARCH,  # Google Search
            Action.TAVILY_SEARCH,   # Tavily AI Search
            
            # Google Docs tools
            Action.GOOGLEDOCS_CREATE_DOCUMENT,
            Action.GOOGLEDOCS_UPDATE_DOCUMENT,
            Action.GOOGLEDOCS_GET_DOCUMENT,
        ]
    )
    
    return tools


def setup_composio_apps() -> ComposioToolSet:
    """
    Setup Composio apps and return the toolset.
    
    Returns:
        ComposioToolSet instance
    """
    toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))
    
    # You can also get all tools from specific apps
    # tools = toolset.get_tools(apps=[App.SERPAPI, App.GOOGLEDOCS])
    
    return toolset


def get_search_tools_only() -> List:
    """
    Get only search-related tools.
    
    Returns:
        List of search tools
    """
    toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))
    
    tools = toolset.get_tools(
        actions=[
            Action.SERPAPI_SEARCH,
            Action.TAVILY_SEARCH,
        ]
    )
    
    return tools


def get_docs_tools_only() -> List:
    """
    Get only Google Docs tools.
    
    Returns:
        List of Google Docs tools
    """
    toolset = ComposioToolSet(api_key=os.getenv("COMPOSIO_API_KEY"))
    
    tools = toolset.get_tools(
        actions=[
            Action.GOOGLEDOCS_CREATE_DOCUMENT,
            Action.GOOGLEDOCS_UPDATE_DOCUMENT,
        ]
    )
    
    return tools