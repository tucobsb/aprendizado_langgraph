from langchain.chat_models import init_chat_model
from langchain_core.callbacks import UsageMetadataCallbackHandler
from rich import print

model_1 = init_chat_model(model="gpt-4o-mini")
model_2 = init_chat_model(  
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",    
    model_provider="openai",
    base_url="http://localhost:8010/v1" 
)

callback = UsageMetadataCallbackHandler()
result_1 = model_1.invoke("Hello", config={"callbacks": [callback]})
result_2 = model_2.invoke("Hello", config={"callbacks": [callback]})
print(callback.usage_metadata)