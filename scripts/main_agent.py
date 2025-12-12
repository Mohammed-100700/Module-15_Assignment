import os
from src.tools.db_tools import db_tools_list
from src.tools.web_search_tool import MedicalWebSearchTool
from src.tools.agent_core import create_main_agent
from dotenv import load_dotenv

def main():
    # Load environment variables (API keys)
    load_dotenv() 
    
    # Check for DB files before starting
    if not all(os.path.exists(os.path.join('databases', f"{name.lower().replace('dbtool', '').replace('disease', '_disease')}.db")) 
               for name in ['HeartDiseaseDBTool', 'CancerDBTool', 'DiabetesDBTool']):
        print("🔴 ERROR: Database files are missing. Please run 'python scripts/1_data_conversion.py' first.")
        return

    # 1. Gather all tools
    all_tools = db_tools_list + [MedicalWebSearchTool]
    
    # 2. Create the main agent executor
    agent_executor = create_main_agent(all_tools)
    
    print("\n--- AI Agent Initialized. Ready to test routing ---")

    # --- Test 1: DB Query (Statistics/Data) ---
    db_query = "What is the average age of patients in the Heart Disease dataset who have been diagnosed with heart disease?"
    print(f"\nQUERY 1 (DB Test): {db_query}")
    response_db = agent_executor.invoke({"input": db_query})
    print(f"\nFINAL ANSWER 1: {response_db['output']}")

    # --- Test 2: Web Search Query (Definition/Symptoms) ---
    web_query = "What are the common symptoms of Type 2 Diabetes?"
    print(f"\nQUERY 2 (Web Test): {web_query}")
    response_web = agent_executor.invoke({"input": web_query})
    print(f"\nFINAL ANSWER 2: {response_web['output']}")
    
    # --- Test 3: DB Query (Different Dataset) ---
    db_query_2 = "Show me the count of records in the Cancer dataset where the texture is rough and the radius is less than 12."
    print(f"\nQUERY 3 (DB Test): {db_query_2}")
    response_db_2 = agent_executor.invoke({"input": db_query_2})
    print(f"\nFINAL ANSWER 3: {response_db_2['output']}")

if __name__ == "__main__":
    main()