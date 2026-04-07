from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model(  
    # model="Qwen/Qwen2.5-14B-Instruct-AWQ",    
    # model_provider="openai",
    # base_url="http://localhost:8010/v1",   

    model="gpt-4o-mini" 
)


chunks = []
full_message = None
for chunk in model.stream("Hi"):
    chunks.append(chunk)
    print(chunk.text)
    full_message = chunk if full_message is None else full_message + chunk

print("*****************")
print(full_message)
print("*****************")
print(chunks)
print("*****************")
print(chunks[0]+chunks[1]+chunks[2]+chunks[-3]+chunks[-2]+chunks[-1]) # Apenas para fins didáticos.
