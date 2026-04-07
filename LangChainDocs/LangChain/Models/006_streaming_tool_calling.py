from langchain.tools import tool
from langchain.chat_models import init_chat_model
from rich import print

@tool
def get_weather(location: str) -> str:
    """Get the weather at a location."""
    return f"It's sunny in {location}."


model = init_chat_model(
    # model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    # model_provider="openai",
    # base_url="http://localhost:8010/v1",

    model="gpt-4o-mini"       
)

tools = [get_weather]
tools_by_name = {t.name: t for t in tools}

model_with_tools = model.bind_tools(tools)

messages = ["What's the weather like in Boston?", "What's the weather like in NY?"]

response = None
for chunk in model_with_tools.stream(messages):
    # Tool call chunks arrive progressively
    for tool_chunk in chunk.tool_call_chunks:
        if name := tool_chunk.get("name"):
            print(f"Tool: {name}")
        if id_ := tool_chunk.get("id"):
            print(f"ID: {id_}")
        if args := tool_chunk.get("args"):
            print(f"Args: {args}")

    response = chunk if response is None else response + chunk
    # print(gathered.tool_calls)

print("****************************")
print(response)

messages.append(response)

for tool_call in response.tool_calls:
    # View tool calls made by the model
    print(f"Tool: {tool_call['name']}")
    print(f"Args: {tool_call['args']}")
  
    tool_result = tools_by_name[tool_call['name']].invoke(tool_call)
    # tool_result = tools_by_name[tool_call['name']].invoke(tool_call['args']) # Desta forma, tool_result setá somente o resultado da fuunção e não uma ToolMessage completa. 
    
    print(tool_result)
    messages.append(tool_result)


final_response = model_with_tools.invoke(messages)
print(final_response)