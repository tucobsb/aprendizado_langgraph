from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model(  
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",    
    model_provider="openai",
    base_url="http://localhost:8010/v1",   

    # model="gpt-4o-mini" 
)


# Neste exemplo, está sem o decorator (ver observação no final do código)
def get_weather(location: str) -> str:
    """Get the weather at a location."""
    ...

model_with_tools = model.bind_tools([get_weather])
response = model_with_tools.invoke("What's the weather in Paris and London?")

print(response)

for tool_call in response.tool_calls:
    print(f"Tool: {tool_call['name']}")
    print(f"Args: {tool_call['args']}")
    print(f"ID: {tool_call['id']}")


# ============================================================
# QUANDO USAR O DECORATOR @tool
# ============================================================
#
# 1. bind_tools() + apenas ler tool_calls da resposta
#    → @tool NÃO é obrigatório.
#    → Função Python simples funciona: o LangChain extrai o schema
#      automaticamente via type annotations e docstring.
#
# 2. create_agent() / create_react_agent()
#    → @tool é OBRIGATÓRIO na prática.
#    → O agente espera objetos BaseTool (com .invoke(), .name, etc.)
#      que só existem após o decorator ser aplicado.
#
# 3. Tool com ToolRuntime (contexto injetado em runtime)
#    → @tool é OBRIGATÓRIO.
#    → O decorator sabe que o parâmetro `runtime: ToolRuntime[...]`
#      NÃO deve ser exposto ao modelo como argumento.
#      Sem @tool, o LangChain trataria `runtime` como parâmetro normal.
#
# REGRA GERAL:
#   Se a tool vai ser EXECUTADA pelo agente → use @tool.
#   Se só vai informar o modelo do schema  → função simples basta.
# ============================================================
