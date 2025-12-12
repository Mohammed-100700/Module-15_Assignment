from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent
from langchain_core.tools import Tool
from pydantic import BaseModel, Field
import os

# Define the input schema for the database tools
class DBInput(BaseModel):
    query: str = Field(description="A natural language question about statistics, counts, averages, or data.")

def create_db_tool(db_file: str, table_name: str, tool_name: str, description_scope: str) -> Tool:
    """Helper function to create a LangChain SQL Agent Tool."""
    db_path = os.path.join('databases', db_file)
    
    if not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found: {db_path}. Run 1_data_conversion.py first!")

    # 1. Initialize LLM
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

    # 2. Connect to the DB (convert to absolute path for Windows compatibility)
    abs_db_path = os.path.abspath(db_path)
    db = SQLDatabase.from_uri(f"sqlite:///{abs_db_path}", include_tables=[table_name])

    # 3. Create the SQL Agent Executor
    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    agent_executor = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        # Use a model that supports function calling (better routing)
        agent_type="openai-tools",
        verbose=False,
    )
    
    # 4. Create the LangChain Tool
    db_tool = Tool(
        name=tool_name,
        description=f"**Use this tool ONLY for questions about {description_scope}.**",
        func=agent_executor.invoke,
        args_schema=DBInput,
    )
    return db_tool

# Instantiate the required DB tools
HeartDiseaseDBTool = create_db_tool(
    "heart_disease.db", "heart_data", 
    "HeartDiseaseDBTool", "statistics, counts, averages, or data from the heart disease dataset"
)

CancerDBTool = create_db_tool(
    "cancer.db", "cancer_data", 
    "CancerDBTool", "statistics, counts, averages, or data from the cancer prediction dataset"
)

DiabetesDBTool = create_db_tool(
    "diabetes.db", "diabetes_data", 
    "DiabetesDBTool", "statistics, counts, averages, or data from the diabetes dataset"
)

# List of DB tools for export
db_tools_list = [HeartDiseaseDBTool, CancerDBTool, DiabetesDBTool]