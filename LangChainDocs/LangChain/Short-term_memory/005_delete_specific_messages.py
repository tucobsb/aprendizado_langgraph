from langchain.messages import RemoveMessage
from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import after_model
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.runtime import Runtime
from langchain_core.runnables import RunnableConfig

from langchain.chat_models import init_chat_model
from rich import print

llm = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
)

@after_model
def delete_old_messages(state: AgentState, runtime: Runtime) -> dict | None:
    """Remove old messages to keep conversation manageable."""
    messages = state["messages"]
    if len(messages) > 2:
        # remove the earliest two messages
        return {"messages": [RemoveMessage(id=m.id) for m in messages[:2]]}
    return None


agent = create_agent(
    # model=llm,   
    "gpt-4o-mini",
    tools=[],
    system_prompt="Please be concise and to the point.",
    middleware=[delete_old_messages],
    checkpointer=InMemorySaver(),
)

config: RunnableConfig = {"configurable": {"thread_id": "1"}}

for event in agent.stream(
    {"messages": [{"role": "user", "content": "hi! I'm bob"}]},
    config,
    stream_mode="values",
):
    print([(message.type, message.content) for message in event["messages"]])

for event in agent.stream(
    {"messages": [{"role": "user", "content": "what's my name?"}]},
    config,
    stream_mode="values",
):
    print([(message.type, message.content) for message in event["messages"]])


# A saída mostra o estado do state["messages"] em cada etapa do fluxo. Veja o que acontece passo a passo:

# Primeira invocação — "hi! I'm bob"

# [('human', "hi! I'm bob")]
# Estado inicial: só a mensagem do usuário chegou, o modelo ainda não respondeu.

# [('human', "hi! I'm bob"), ('ai', 'Hi Bob! How can I help you today?')]
# O modelo respondeu. Agora há 2 mensagens. O middleware delete_old_messages verifica: len(messages) > 2? Não (são 2), então não apaga nada.

# Segunda invocação — "what's my name?"

# [('human', "hi! I'm bob"), ('ai', 'Hi Bob! ...'), ('human', "what's my name?")]
# A nova mensagem do usuário foi adicionada. Agora são 3 mensagens, mas o modelo ainda não respondeu.

# [('human', "hi! I'm bob"), ('ai', 'Hi Bob! ...'), ('human', "what's my name?"), ('ai', 'Your name is Bob.')]
# O modelo respondeu. Agora são 4 mensagens. O middleware dispara: len > 2, então remove as 2 primeiras ("hi! I'm bob" e "Hi Bob!...").

# [('human', "what's my name?"), ('ai', 'Your name is Bob.')]
# Estado final após a remoção: sobram apenas as 2 últimas mensagens.

# Resumo do mecanismo:

# O middleware @after_model executa depois de cada resposta do modelo. Ele mantém o histórico enxuto: sempre que há mais de 2 mensagens, elimina as mais antigas, deixando só as 2 mais recentes. Isso é uma estratégia de gerenciamento de memória de curto prazo — evita que o contexto cresça indefinidamente.