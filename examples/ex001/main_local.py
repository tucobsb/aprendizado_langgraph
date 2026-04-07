from langchain.chat_models import init_chat_model

llm = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",  
    api_key="local",   
    temperature=0.3,
)

resp = llm.invoke("Olá, como vai?")
print(resp.content)

