# https://docs.langchain.com/oss/python/langchain/agents#structured-output
from dataclasses import dataclass
from pydantic import BaseModel
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain.agents.structured_output import ProviderStrategy
from langchain.chat_models import init_chat_model
from rich import print


class ContactInfo(BaseModel):
    name: str
    email: str
    phone: str

## Usando dataclass
# @dataclass
# class ContactInfo:
#     name: str
#     email: str
#     phone: str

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

## ToolStrategy
# agent = create_agent(
#     model=model,
#     # tools=[search_tool],
#     response_format=ToolStrategy(ContactInfo)
# )

## ProviderStrategy
agent = create_agent(
    model=model,
    # tools=[search_tool],
    response_format=ProviderStrategy(ContactInfo)
)

result = agent.invoke({
    "messages": [{"role": "user", "content": "Extract contact info from: John Doe, john@example.com, (555) 123-4567"}]
})

# result["structured_response"]
# ContactInfo(name='John Doe', email='john@example.com', phone='(555) 123-4567')

# print(result["structured_response"])

print(result)

