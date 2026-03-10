from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_experimental.sql import SQLDatabaseChain
from langchain_core.prompts import PromptTemplate
from config import get_openrouter_api_key, get_db_config

llm = ChatOpenAI(
    model="google/gemma-3-4b-it:free",
    openai_api_key=get_openrouter_api_key(),
    openai_api_base="https://openrouter.ai/api/v1"
)

db_config = get_db_config()
db_connection_string = f"postgresql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}"

db = SQLDatabase.from_uri(
    db_connection_string,
    include_tables=['appointments']
)

prompt = PromptTemplate(
    input_variables=["input", "table_info", "top_k"],
    template="""Given the following SQL tables:
{table_info}

Question: {input}
1. First, generate the SQL query (ONLY the code , NO markdown, NO explanations. NO backticks.).
2. After the system gets the result, your final answer should be in natural english.
SQL:"""
)

chain = SQLDatabaseChain.from_llm(llm, db, verbose=True, prompt=prompt)

result = chain.invoke({"query": "كم  عدد المواعيد في جدول المواعيد؟"})
print(result["result"])