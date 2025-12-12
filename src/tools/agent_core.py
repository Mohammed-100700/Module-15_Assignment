from langchain_classic.agents.agent import AgentExecutor
from langchain_classic.agents import create_tool_calling_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv

# Load the environment variables
load_dotenv() 

def create_main_agent(all_tools: list) -> AgentExecutor:
    """Initializes the main AI Agent with routing logic."""
    
    # 1. Initialize the LLM
    llm = ChatOpenAI(model="gpt-3.5-turbo-0125", temperature=0)

    # 2. Define the System Prompt for Routing (Crucial for Task 4)
    system_prompt = (
        "You are a helpful Multi-Tool Medical Agent. Your primary goal is to route the user's question "
        "to the correct tool based on its intent, and then provide a clear, natural language answer.\n\n"
        "**Routing Rules:**\n"
        "1. **Use a DB Tool (HeartDiseaseDBTool, etc.)** if the question asks for **statistics, data, averages, or numbers** from a specific dataset. "
        "2. **Use the MedicalWebSearchTool** if the question asks for **definition, symptoms, causes, or cure** "
        "   (general medical knowledge).\n"
        "Carefully read the tool descriptions and choose only ONE tool that is most appropriate."
    )

    # 3. Define the Prompt Template
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ]
    )
    
    # 4. Create the agent (Tool Calling Agent is excellent for routing)
    main_agent = create_tool_calling_agent(llm, all_tools, prompt)

    # 5. Create the Agent Executor
    agent_executor = AgentExecutor(
        agent=main_agent,
        tools=all_tools,
        verbose=True, # Shows the thought process and routing
    )
    
    return agent_executor