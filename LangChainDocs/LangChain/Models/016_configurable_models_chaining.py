from langchain.chat_models import init_chat_model
from rich import print

draft_model = init_chat_model(
    model="gpt-4o-mini",
    config_prefix="draft",
    configurable_fields=("temperature",),
)

review_model = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",
    api_key="local",
    config_prefix="review",
    configurable_fields=("temperature",),
)

# Posso trocar cada um independentemente:
config = {
    "configurable": {
        "draft_temperature": 0,  # só muda o de rascunho
        "review_temperature": 1, # só muda o de revisão
    }
}

draft_response = draft_model.invoke("Write a short draft about AI.", config=config)
print("[bold]Draft:[/bold]", draft_response.content)

review_response = review_model.invoke(
    f"Review this text and give feedback:\n{draft_response.content}", config=config
)
print("********************************")
print("[bold]Review:[/bold]", review_response.content)
