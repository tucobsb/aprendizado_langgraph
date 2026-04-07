# https://docs.langchain.com/oss/python/langchain/short-term-memory#trim-messages

from langchain.messages import RemoveMessage
from langgraph.graph.message import REMOVE_ALL_MESSAGES
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_model
from langgraph.runtime import Runtime
from langchain_core.runnables import RunnableConfig
from typing import Any

from langchain.chat_models import init_chat_model
from rich import print

llm = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
)

@before_model
def trim_messages(state: AgentState, runtime: Runtime) -> dict[str, Any] | None:
    """Keep only the last few messages to fit context window."""
    messages = state["messages"]

    if len(messages) <= 3:
        return None  # No changes needed

    first_msg = messages[0] # Geralmente é a mensagem de sistema (system prompt) ou o contexto inicial — algo que nunca deve ser descartado.
    
    # Se é par, mantém as três últimas e, se é ímpar, mantém as quatro últimas.
    # Essa lógica ocorre para manter o alinhamento correto user/assistant no histórico.
    # Conversas válidas alternam entre as duas roles, então pegar um número par ou ímpar de mensagens recentes garante que o par esteja correto.
    recent_messages = messages[-3:] if len(messages) % 2 == 0 else messages[-4:]
    new_messages = [first_msg] + recent_messages

    return {
        "messages": [
            RemoveMessage(id=REMOVE_ALL_MESSAGES),
            *new_messages
        ]
    }

agent = create_agent(
    model=llm,   
    middleware=[trim_messages],
    checkpointer=InMemorySaver(),
)

config: RunnableConfig = {"configurable": {"thread_id": "1"}}

response_1 = agent.invoke({"messages": "hi, my name is bob"}, config)
response_2 = agent.invoke({"messages": "write a short poem about cats"}, config)
response_3 = agent.invoke({"messages": "now do the same but for dogs"}, config)
final_response = agent.invoke({"messages": "what's my name?"}, config)

final_response["messages"][-1].pretty_print()
"""
================================== Ai Message ==================================

Your name is Bob. You told me that earlier.
If you'd like me to call you a nickname or use a different name, just say the word.
"""


# A função trim_messages conta número de mensagens, não tokens.
# Ela pega literalmente as últimas 3 ou 4 mensagens da lista,
# não importa se cada mensagem tem 5 tokens ou 5000 tokens.

# PROBLEMA: Uma única mensagem longa (ex: o LLM gerando um poema extenso)
# pode consumir tanto contexto quanto 10 mensagens curtas.
# Essa abordagem ignora completamente isso.

# COMO FAZER DIREITO: LangChain tem um utilitário nativo para isso:

#     from langchain_core.messages import trim_messages

#     trim_messages(
#         messages,
#         max_tokens=4096,       # limite real de tokens
#         strategy="last",       # mantém as últimas
#         token_counter=llm,     # usa o próprio modelo para contar
#         include_system=True,   # preserva a system message
#         allow_partial=False,
#     )

# Esse sim respeita o limite de tokens real, usando o tokenizador do modelo.

# RESUMO:
#     - trim_messages do arquivo   → corta por número de mensagens (simples, impreciso)
#     - trim_messages do LangChain → corta por número de tokens (correto)

# A implementação abaixo é uma simplificação — funciona para prototipagem,
# mas em produção o risco é estourar o contexto com poucas mensagens longas.
