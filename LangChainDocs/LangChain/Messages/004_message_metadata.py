from langchain.messages import SystemMessage, HumanMessage, AIMessage
from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model(  
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",    
    model_provider="openai",
    base_url="http://localhost:8010/v1",    
)

human_msg = HumanMessage(
    content="Hello!",
    name="alice",
    id="msg_123",
    additional_kwargs={"session_id": "sess_456", "language": "pt-br"},
)

# Acessar os metadados antes ou depois do invoke
print(human_msg.id)        # "msg_123"
print(human_msg.name)      # "alice"
print(human_msg.content)   # "Hello!"
print(human_msg.additional_kwargs.get("session_id"))  # "sess_456"

messages = [
    SystemMessage("You are an assistent"),
    human_msg,
   
]
response = model.invoke(messages)


print(response)

