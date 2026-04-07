from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver  

from langchain.tools import tool, ToolRuntime
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from rich import print

# Access custom state fields
@tool
def get_user_info(pref_name: str, runtime: ToolRuntime) -> str:
    """Get a user info."""
    preferences = runtime.state.get("user_info", {})
    return preferences.get(pref_name, "Not set")


llm = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
    temperature=0.3,

    # model="gpt-4o-mini",
    # model_provider="openai",
    # temperature=0.3,    
)

agent = create_agent(  
    model=llm,
    tools=[get_user_info],
    checkpointer=InMemorySaver(),
)

result_0 = agent.invoke(
    {"messages": [{"role": "user", "content": "Hi! My name is Bob."}]},
    {"configurable": {"thread_id": "1"}},
)


print(result_0)

result_1 = agent.invoke(
    {"messages": [{"role": "user", "content": "What's my name?"}]},
    {"configurable": {"thread_id": "1"}}, # Ao mudar a thread, muda-se a memória utilizada.
)

print(result_1)