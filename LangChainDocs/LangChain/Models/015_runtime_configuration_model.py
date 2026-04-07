from langchain.chat_models import init_chat_model
from rich import print

configurable_model = init_chat_model(
    temperature=0,
    configurable_fields=["model", "model_provider", "base_url", "api_key"], # Se for configurar somente o model, não precisa dessa linha.
)

response_1 = configurable_model.invoke(
    "what's your name",
    config={"configurable": {"model": "gpt-4o-mini"}},  # Run with GPT-4o-mini
)
print(response_1.content)

response_2 = configurable_model.invoke(
    "what's your name",
    config={
        "configurable": {
            "model": "Qwen/Qwen2.5-14B-Instruct-AWQ",
            "model_provider": "openai",
            "base_url": "http://localhost:8010/v1",
            "api_key": "local",
        }
    },
)
print(response_2.content)
