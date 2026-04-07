from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model(
    model="gpt-4o-mini",
    model_provider="openai"
).bind(logprobs=True)

# model = init_chat_model(  
#     model="Qwen/Qwen2.5-14B-Instruct-AWQ",    
#     model_provider="openai",
#     base_url="http://localhost:8010/v1" 
# ).bind(logprobs=True)


response = model.invoke("Why do parrots talk?")
print(response)
print(response.response_metadata["logprobs"])