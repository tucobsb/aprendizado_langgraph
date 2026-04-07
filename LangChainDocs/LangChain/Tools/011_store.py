from typing import Any
from langgraph.store.memory import InMemoryStore
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain_openai import ChatOpenAI
from langchain.chat_models import init_chat_model
from rich import print

## For production deployments, use a persistent store implementation like PostgresStore instead of InMemoryStore.

# ── Usuarios ──────────────────────────────────────────────────────────────────

@tool
def get_usuario(user_id: str, runtime: ToolRuntime) -> str:
    """Look up usuario info."""
    store = runtime.store
    usuario = store.get(("usuarios",), user_id)
    return str(usuario.value) if usuario else "Usuario não encontrado."

@tool
def save_usuario(user_id: str, user_info: dict[str, Any], runtime: ToolRuntime) -> str:
    """Save usuario info."""
    store = runtime.store
    store.put(("usuarios",), user_id, user_info)
    return "Usuario salvo com sucesso."

# ── Produtos ──────────────────────────────────────────────────────────────────

@tool
def get_produto(produto_id: str, runtime: ToolRuntime) -> str:
    """Look up produto info."""
    store = runtime.store
    produto = store.get(("produtos",), produto_id)
    return str(produto.value) if produto else "Produto não encontrado."

@tool
def save_produto(produto_id: str, produto_info: dict[str, Any], runtime: ToolRuntime) -> str:
    """Save produto info."""
    store = runtime.store
    store.put(("produtos",), produto_id, produto_info)
    return "Produto salvo com sucesso."

# ── Model & Agent ─────────────────────────────────────────────────────────────

# model = ChatOpenAI(model="gpt-4.1")

model = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
    temperature=0.3,
)

store = InMemoryStore()
agent = create_agent(
    model,
    tools=[get_usuario, save_usuario, get_produto, save_produto],
    store=store
)

# ── Exemplos ──────────────────────────────────────────────────────────────────

# Salvar usuario
result_0 = agent.invoke({
    "messages": [{"role": "user", "content": "Salve o seguinte usuario: userid: abc123, nome: Foo, idade: 25, email: foo@langchain.dev"}]
})
print(result_0)

# Salvar produto
result_1 = agent.invoke({
    "messages": [{"role": "user", "content": "Salve o seguinte produto: produto_id: prod-01, nome: Notebook, preco: 3500.00"}]
})
print(result_1)

# Buscar usuario
result_2 = agent.invoke({
    "messages": [{"role": "user", "content": "Busque as informações do usuario com id 'abc123'"}]
})
print(result_2)

# Buscar produto
result_3 = agent.invoke({
    "messages": [{"role": "user", "content": "Busque as informações do produto com id 'prod-01'"}]
})
print(result_3)
