from langchain_community.utilities.tavily_search import TavilySearchAPIWrapper
from langchain_core.tools import Tool
from pydantic import BaseModel, Field

# Define the input schema for the web search tool
class MedicalWebSearchInput(BaseModel):
    query: str = Field(description="A medical query for general web search, e.g., symptoms, definitions, causes, or cures.")

def create_web_search_tool() -> Tool:
    """Creates the MedicalWebSearchTool using the Tavily Search API."""
    
    # 1. Create the Search Wrapper
    search = TavilySearchAPIWrapper()

    # 2. Create the LangChain Tool
    MedicalWebSearchTool = Tool(
        name="MedicalWebSearchTool",
        description="**Use this tool ONLY for general medical knowledge like definition, symptoms, causes, or cure.**",
        func=search.run,
        args_schema=MedicalWebSearchInput
    )
    return MedicalWebSearchTool

MedicalWebSearchTool = create_web_search_tool()