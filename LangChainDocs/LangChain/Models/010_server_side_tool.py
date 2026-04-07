from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model("gpt-4.1-mini")

tool = {"type": "web_search"}
model_with_tools = model.bind_tools([tool])

response = model_with_tools.invoke("What was a positive news story from today?")

print(response)
print("************************")
print(response.content_blocks)