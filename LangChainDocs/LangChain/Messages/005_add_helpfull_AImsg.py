from langchain.messages import AIMessage, SystemMessage, HumanMessage
from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model(  
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",    
    model_provider="openai",
    base_url="http://localhost:8010/v1",    
)
# Create an AI message manually (e.g., for conversation history)
ai_msg = AIMessage("I'd be happy to help you with that question!")

# Add to conversation history
messages = [
    SystemMessage("You are a helpful assistant"),
    HumanMessage("Can you help me?"),
    ai_msg,  # Insert as if it came from the model
    HumanMessage("Great! What's 2+2?")
]

response = model.invoke(messages)

print("******************")
print(response)
print("******************")
print(response.content)
print("******************")
print(response.text)
print("******************")
print(response.content_blocks)
print("******************")
print(response.response_metadata.get("modell_name","nothing"))
print("******************")
print(response.response_metadata["model_name"])
print("******************")

"""
Casos de uso práticos:

Prefill de resposta — Você quer que o modelo continue a partir de um ponto específico, não começar do zero.

Bootstrapping de conversa — Você quer iniciar um chat que "já começou", sem precisar ter feito a chamada real anterior.

Steering de comportamento — Injetar uma AIMessage que estabelece um tom, estilo ou comprometimento que você quer que o modelo mantenha. Ex: se a AIMessage diz "Vou responder sempre em bullet points", o modelo tende a continuar esse padrão.

Replay/restore de sessão — Restaurar um histórico salvo em banco de dados para continuar uma conversa anterior.

No seu código, o efeito prático é que o modelo assume que já concordou em ajudar ("I'd be happy to help!") e responde ao "What's 2+2?" dentro desse contexto de cordialidade já estabelecido.
"""