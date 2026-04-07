# https://docs.langchain.com/oss/python/langchain/agents#memory
from langchain.agents import AgentState
from langchain.agents.middleware import AgentMiddleware
from typing import Any
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from rich import print

class CustomState(AgentState):    
    user_preferences: dict  

class CustomMiddleware(AgentMiddleware):    
    state_schema = CustomState
    # tools = [tool1, tool2]   

    def before_model(self, state: CustomState, runtime) -> dict[str, Any] | None:
        ...

model = init_chat_model(  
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
    model=model,
    # tools=tools,
    # state_schema=CustomState # usando state_schema
    middleware=[CustomMiddleware()] # usando middleware (preferred)
)

# The agent can now track additional state beyond messages
result = agent.invoke({
    "messages": [{"role": "user", "content": "I prefer technical explanations"}],
    "user_preferences": {"style": "technical", "verbosity": "detailed"},
})

print(result)