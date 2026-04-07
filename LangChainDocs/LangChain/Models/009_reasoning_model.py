from langchain.chat_models import init_chat_model
from rich import print

model = init_chat_model(
    model="claude-sonnet-4-5", # Os modelos da Openai não expõem os passos de raciocínio na resposta via API
    model_provider="anthropic",
)

## Streaming com reasoning
for chunk in model.stream("Why do parrots have colorful feathers?"):
    reasoning_steps = [r for r in chunk.content_blocks if r["type"] == "reasoning"]
    print(reasoning_steps if reasoning_steps else chunk.text)

## Invoke com reasoning
response = model.invoke("Why do parrots have colorful feathers?")
reasoning_steps = [b for b in response.content_blocks if b["type"] == "reasoning"]
print(" ".join(step["reasoning"] for step in reasoning_steps))
