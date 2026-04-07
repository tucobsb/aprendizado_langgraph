# pip install -qU langchain "langchain[anthropic]"
# from langchain.agents import create_agent

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from rich import print

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


llm = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
    temperature=0.3,

    # model="gpt-4o-mini",
    # model_provider="openai",
    # temperature=0.3,
    # max_tokens=20,
)

agent = create_agent(
    #  model="claude-sonnet-4-6",
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant. Always respond in Portuguese (Brazil).",
)

# Run the agent
resposta=agent.invoke(
    {"messages": [{"role": "user", "content": "qual é o tempo em São Francisco?"}]}
)

print(resposta)