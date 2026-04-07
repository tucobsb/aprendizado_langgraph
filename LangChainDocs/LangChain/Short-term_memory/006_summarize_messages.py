# https://docs.langchain.com/oss/python/langchain/short-term-memory#summarize-messages

from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.runnables import RunnableConfig


checkpointer = InMemorySaver()

agent = create_agent(
    model="gpt-4o-mini",
    tools=[],
    middleware=[
        SummarizationMiddleware(
            model="gpt-4o-mini",
            trigger=("tokens", 4000),
            keep=("messages", 20)
        )
    ],
    checkpointer=checkpointer,
)

config: RunnableConfig = {"configurable": {"thread_id": "1"}}
agent.invoke({"messages": "hi, my name is bob"}, config)
agent.invoke({"messages": "write a short poem about cats"}, config)
agent.invoke({"messages": "now do the same but for dogs"}, config)
final_response = agent.invoke({"messages": "what's my name?"}, config)

final_response["messages"][-1].pretty_print()
"""
================================== Ai Message ==================================

Your name is Bob!
"""

# SummarizationMiddleware gerencia o histórico de mensagens automaticamente para evitar
# que o contexto cresça indefinidamente. Ele opera com dois parâmetros principais:
#
#   trigger=("tokens", 4000)  → dispara o resumo quando a conversa atinge 4.000 tokens
#   keep=("messages", 20)     → preserva as últimas 20 mensagens intactas após o resumo
#
# O resumo é aplicado apenas nas mensagens ANTERIORES às últimas 20.
# As mensagens dentro da janela de retenção nunca são resumidas.
#
# Caso extremo: se 4.000 tokens forem atingidos com menos de 20 mensagens,
# todas as mensagens caem dentro da janela de retenção e não sobra nada para resumir.
# O middleware dispara mas não faz nada de efetivo — o contexto continua crescendo.
# Para cobrir esse cenário, considere usar keep=("tokens", N) em vez de contagem de mensagens.
# Na dúvida, perguntar para o Cloude Code
