import os
from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from rich import print

# model = init_chat_model("gpt-4o-mini")
model = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
    temperature=0.3,

    # model="gpt-4o-mini",
    # model_provider="openai",
    # temperature=0.3,
    # max_tokens=20,
)

system_message = SystemMessage("Comporte-se como um especialista em botânica.")
human_message = HumanMessage("Qual tipo de flor é mais querida pelas abelhas?")
conversation = [system_message, human_message]


## Posso utilizar dicts também, que são convertidos automaticamente pelo LangChain para objetos de mensagem correspondentes antes de chamar o modelo.
# conversation = [
#     {"role": "system", "content": "Comporte-se como um especialista em botânica."},
#     {"role": "user", "content": "Qual tipo de flor é mais querida pelas abelhas?"}
# ]

# response = model.invoke("Qual tipo de flor é mais querida pelas abelhas?")
# print(conversation)
response = model.invoke(conversation)

## Ao chamar os modelos diretamente, a saída é sempre a mensagem AIMessage
print(response)