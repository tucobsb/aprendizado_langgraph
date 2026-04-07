from langchain.chat_models import init_chat_model
from langchain_core.callbacks import BaseCallbackHandler
from rich import print

model = init_chat_model(model="gpt-4o-mini")

class MyCallbackHandler(BaseCallbackHandler):
    def on_llm_start(self, serialized, prompts, **kwargs):
        print(f"[bold green]LLM started[/bold green] with prompts: {prompts}")

    def on_llm_end(self, response, **kwargs):
        print(f"[bold blue]LLM finished[/bold blue] with response: {response}")

my_callback_handler = MyCallbackHandler()

response = model.invoke(
    "Tell me a joke",
    config={
        "run_name": "joke_generation",      # Custom name for this run
        "tags": ["humor", "demo"],          # Tags for categorization
        "metadata": {"user_id": "123"},     # Custom metadata
        "callbacks": [my_callback_handler], # Callback handlers
    }
)

print(response)
