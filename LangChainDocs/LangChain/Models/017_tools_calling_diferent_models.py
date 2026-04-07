"""
O exemplo da documentação usa Pydantic puro porque o objetivo é demonstrar apenas a 
etapa de decisão do modelo — ou seja, verificar se ele consegue identificar quais 
ferramentas chamar e com quais argumentos. Para isso, basta o esquema. 
A implementação (o que a ferramenta realmente faz) é irrelevante para o que estava sendo 
ensinado ali, que era o funcionamento de modelos configuráveis com bind_tools
"""
from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model
from rich import print

class GetWeather(BaseModel):
    """Get the current weather in a given location"""
    location: str = Field(description="The city and state, e.g. San Francisco, CA")


class GetPopulation(BaseModel):
    """Get the current population in a given location"""
    location: str = Field(description="The city and state, e.g. San Francisco, CA")


model = init_chat_model(
    temperature=0,
    # Se for configurar somente o model, não precisa dessa linha:
    configurable_fields=["model", "model_provider", "base_url", "api_key"],
)

model_with_tools = model.bind_tools([GetWeather, GetPopulation])

response1 = model_with_tools.invoke(
    "what's bigger in 2024 LA or NYC", config={"configurable": {"model": "gpt-4o-mini"}}
)

print(response1)

response2 = model_with_tools.invoke(
    "what's bigger in 2024 LA or NYC", config={
        "configurable": {
            "model": "Qwen/Qwen2.5-14B-Instruct-AWQ",
            "model_provider": "openai",
            "base_url": "http://localhost:8010/v1",
            "api_key": "local",
        }}
)

print(response2)