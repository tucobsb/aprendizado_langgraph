# https://docs.langchain.com/oss/python/langchain/agents#streaming

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from rich import print
from langchain.messages import AIMessage, HumanMessage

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
    system_prompt="You are a helpful assistant. Be concise and accurate."
)

# The system prompt will be set dynamically based on context
# result = agent.invoke(
#     {"messages": [{"role": "user", "content": "Explain machine learning in 2000 words."}]},   
# )

# print(result)

## Cada HumanMessage e AIMessage durante todo o fluxo do grafo é exibida assim que for gerada.
## Para grafos simples, como este, não tem diferença alguma praticamente.
for chunk in agent.stream({
    "messages": [{"role": "user", "content": "Explain machine learning in 2000 words."}]
}, stream_mode="values"):
    # Each chunk contains the full state at that point   
    latest_message = chunk["messages"][-1]
    if latest_message.content:
        if isinstance(latest_message, HumanMessage):
            print(f"User: {latest_message.content}")
        elif isinstance(latest_message, AIMessage):
            print(f"Agent: {latest_message.content}")
    elif latest_message.tool_calls:
        print(f"Calling tools: {[tc['name'] for tc in latest_message.tool_calls]}")