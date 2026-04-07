from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage, AIMessageChunk
from rich import print

model = init_chat_model("gpt-4o-mini")
# model = init_chat_model(
#     # model="Qwen/Qwen2.5-14B-Instruct-AWQ",
#     # model_provider="openai",
#     # base_url="http://localhost:8010/v1",
#     # api_key="local",
#     # temperature=0.3,

#     # model="gpt-4o-mini",
#     # model_provider="openai",
#     # temperature=0.3,
#     # max_tokens=20,
# )

system_message = SystemMessage("Comporte-se como um especialista em botânica.")
human_message = HumanMessage("Qual tipo de flor é mais querida pelas abelhas?")
conversation = [system_message, human_message]


# for chunk in model.stream("Qual tipo de flor é mais querida pelas abelhas?"):
#     print(chunk.text, end="|", flush=True)

for chunk in model.stream(conversation):
    # print(chunk.text, end="|", flush=True)
    print(chunk.text, end="", flush=True)


## Cada chunk é do tipo AIMessageChunk (observar exemplo a seguir para melhor compreensão).
## No exemplo a seguir, a mensagem final pode ser resgatada para ser agregada ao contexto posteriormente.

# full = None  # None | AIMessageChunk
# # full = AIMessageChunk("")

# for chunk in model.stream("Qual a cor do céu em uma frase?"):
#     full = chunk if full is None else full + chunk
#     print(full.text)
#     # print(full)
#     # print(chunk)

# print("**********************")
# print(full)
# print("**********************")
# print(full.content_blocks)
# print("**********************")
# print(full.text)