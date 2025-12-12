# Medical AI Agent - Multi-Tool Routing System

A sophisticated AI agent that intelligently routes medical queries to the appropriate tool - either database queries for statistical analysis or web search for general medical knowledge. Built with LangChain and OpenAI.

## 🎯 Features

- **Intelligent Routing**: Automatically determines whether to query local databases or search the web based on query intent
- **Database Tools**: Query medical datasets (Heart Disease, Cancer, Diabetes) for statistics, averages, counts, and data analysis
- **Web Search Tool**: Access general medical knowledge including symptoms, definitions, causes, and treatments via Tavily Search API
- **Multi-Dataset Support**: Query across three different medical datasets seamlessly
- **Natural Language Interface**: Ask questions in plain English and get comprehensive answers

## 📋 Prerequisites

- Python 3.11 or higher
- OpenAI API key
- Tavily API key (for web search functionality)
- CSV data files (heart.csv, cancer.csv, diabetes.csv) in the `data/` directory

## 🚀 Installation

### 1. Clone or Navigate to the Project

```bash
cd "D:\Projects\Module 15 Assignment"
```

### 2. Create and Activate Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root directory:

```env
OPENAI_API_KEY=your_openai_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

**Getting API Keys:**
- **OpenAI API Key**: Sign up at [OpenAI Platform](https://platform.openai.com/) and create an API key
- **Tavily API Key**: Sign up at [Tavily](https://tavily.com/) and get your API key

## 📁 Project Structure

```
Module 15 Assignment/
├── data/                      # CSV data files
│   ├── heart.csv
│   ├── cancer.csv
│   └── diabetes.csv
├── databases/                 # SQLite databases (generated)
│   ├── heart_disease.db
│   ├── cancer.db
│   └── diabetes.db
├── scripts/                   # Main scripts
│   ├── 1_data_conversion.py   # Converts CSV to SQLite
│   └── main_agent.py          # Main agent runner
├── src/
│   └── tools/                 # Agent tools and core
│       ├── agent_core.py      # Main agent creation logic
│       ├── db_tools.py        # Database query tools
│       └── web_search_tool.py # Web search tool
├── requirements.txt           # Python dependencies
├── .env                       # API keys (create this)
└── README.md                  # This file
```

## 🔧 Setup Steps

### Step 1: Prepare Data Files

Place your CSV files in the `data/` directory:
- `data/heart.csv`
- `data/cancer.csv`
- `data/diabetes.csv`

### Step 2: Convert CSV to SQLite Databases

```bash
python scripts/1_data_conversion.py
```

This script will:
- Create necessary directories (`data/` and `databases/`)
- Read CSV files and clean column names
- Convert them to SQLite databases in the `databases/` folder

**Expected Output:**
```
✅ Created data/ and databases/ directories.
--- Starting Task 1: Converting CSVs to SQLite DBs ---
✅ Created heart_disease.db with table 'heart_data'. Saved to databases/.
✅ Created cancer.db with table 'cancer_data'. Saved to databases/.
✅ Created diabetes.db with table 'diabetes_data'. Saved to databases/.
--- Task 1 Complete ---
```

### Step 3: Run the AI Agent

```bash
python scripts/main_agent.py
```

The agent will automatically:
1. Check for database files
2. Initialize all tools (database tools + web search tool)
3. Create the main agent with routing logic
4. Run three test queries to demonstrate routing

## 💡 Usage Examples

### Database Queries (Statistics/Data)

The agent routes to database tools when queries ask for:
- Statistics, averages, counts
- Data from specific datasets
- Numerical analysis

**Example Queries:**
- "What is the average age of patients in the Heart Disease dataset who have been diagnosed with heart disease?"
- "Show me the count of records in the Cancer dataset where the texture is rough and the radius is less than 12."
- "What is the maximum cholesterol level in the diabetes dataset?"

### Web Search Queries (General Knowledge)

The agent routes to web search when queries ask for:
- Definitions, symptoms, causes
- General medical knowledge
- Treatment information

**Example Queries:**
- "What are the common symptoms of Type 2 Diabetes?"
- "What causes heart disease?"
- "What is the definition of cancer?"

## 🔍 How Routing Works

The agent uses intelligent routing based on query intent:

1. **Database Tools** are used when the query asks for:
   - Statistics, data, averages, or numbers
   - Information from a specific dataset
   - Counts or aggregations

2. **Web Search Tool** is used when the query asks for:
   - Definitions, symptoms, causes, or cures
   - General medical knowledge
   - Information not in the local datasets

The routing is handled automatically by the agent's system prompt and tool descriptions.

## 🛠️ Customization

### Adding New Datasets

1. Add your CSV file to the `data/` directory
2. Update `scripts/1_data_conversion.py` to include your dataset:
   ```python
   datasets = [
       ("heart.csv", "heart_disease.db", "heart_data"),
       ("cancer.csv", "cancer.db", "cancer_data"),
       ("diabetes.csv", "diabetes.db", "diabetes_data"),
       ("your_file.csv", "your_db.db", "your_table"),  # Add here
   ]
   ```
3. Create a new tool in `src/tools/db_tools.py`:
   ```python
   YourDBTool = create_db_tool(
       "your_db.db", "your_table",
       "YourDBTool", "description of your dataset"
   )
   ```
4. Add it to `db_tools_list` in the same file

### Modifying Agent Behavior

Edit `src/tools/agent_core.py` to:
- Change the system prompt
- Modify routing rules
- Adjust LLM model or temperature

## 🐛 Troubleshooting

### Error: "Database files are missing"
**Solution**: Run `python scripts/1_data_conversion.py` first to create the databases.

### Error: "The api_key client option must be set"
**Solution**: Create a `.env` file with your `OPENAI_API_KEY` and `TAVILY_API_KEY`.

### Error: "ModuleNotFoundError: No module named 'src'"
**Solution**: Make sure you're running the script from the project root directory and have set `PYTHONPATH`:
```powershell
$env:PYTHONPATH="D:\Projects\Module 15 Assignment"
python scripts/main_agent.py
```

### Import Errors
**Solution**: Ensure the virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

## 📦 Dependencies

- **pandas**: Data manipulation and CSV handling
- **sqlalchemy**: Database operations
- **openai**: OpenAI API client
- **langchain**: Core LangChain framework
- **langchain-community**: Community integrations
- **langchain-openai**: OpenAI integration for LangChain
- **tiktoken**: Token counting
- **tavily-python**: Tavily Search API client
- **python-dotenv**: Environment variable management

## 📝 Notes

- The agent uses GPT-3.5-turbo by default. You can change the model in `src/tools/agent_core.py` and `src/tools/db_tools.py`
- Database queries are executed using SQL agents that can handle natural language to SQL conversion
- The web search tool uses Tavily API for real-time medical information retrieval
- All database paths are automatically converted to absolute paths for Windows compatibility

## 🤝 Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## 📄 License

This project is part of a module assignment. Please refer to your course guidelines for usage and distribution terms.

---

**Happy Querying! 🚀**

