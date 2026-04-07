# https://docs.langchain.com/oss/python/langchain/short-term-memory#customizing-agent-memory

from langchain.agents import create_agent, AgentState
from langgraph.checkpoint.memory import InMemorySaver


from langchain.tools import tool, ToolRuntime
from langchain.tools import tool

from langchain.chat_models import init_chat_model
from rich import print


# Access custom state fields
@tool
def get_user_id(runtime: ToolRuntime) -> str:
    """Get the current user's user_id."""
    return runtime.state.get("user_id", "Not set")

class CustomAgentState(AgentState):
    user_id: str
    preferences: dict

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
    # "gpt-5",
    model=llm,
    tools=[get_user_id],
    state_schema=CustomAgentState,
    checkpointer=InMemorySaver(),
)

# Custom state can be passed in invoke
result_0 = agent.invoke(
    {
        "messages": [{"role": "user", "content": "Hello"}],
        "user_id": "user_123",
        "preferences": {"theme": "dark"}
    },
    {"configurable": {"thread_id": "1"}})


result_1 = agent.invoke(
    {
        "messages": [{"role": "user", "content": "Qual meu user_id?"}],       
    },
    {"configurable": {"thread_id": "1"}})

print(result_1)


