from langchain.agents import create_agent

from langgraph.checkpoint.postgres import PostgresSaver  

from langchain.tools import tool, ToolRuntime
from langchain.tools import tool

# Access custom state fields
@tool
def get_user_info(pref_name: str, runtime: ToolRuntime) -> str:
    """Get a user info."""
    preferences = runtime.state.get("user_info", {})
    return preferences.get(pref_name, "Not set")


DB_URI = "postgresql://postgres:postgres@localhost:5442/postgres?sslmode=disable"
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    checkpointer.setup() # auto create tables in PostgreSQL
    agent = create_agent(
        "gpt-5",
        tools=[get_user_info],
        checkpointer=checkpointer,
    )