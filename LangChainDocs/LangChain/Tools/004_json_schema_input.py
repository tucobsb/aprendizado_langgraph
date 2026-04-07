from langchain.tools import tool

weather_schema = {
    "type": "object",
    "properties": {
        "location": {"type": "string"},
        "units": {"type": "string"},
        "include_forecast": {"type": "boolean"}
    },
    "required": ["location", "units", "include_forecast"]
}

@tool(args_schema=weather_schema)
def get_weather(location: str, units: str = "celsius", include_forecast: bool = False) -> str:
    """Get current weather and optional forecast."""
    temp = 22 if units == "celsius" else 72
    result = f"Current weather in {location}: {temp} degrees {units[0].upper()}"
    if include_forecast:
        result += "\nNext 5 days: Sunny"
    return result

"""
┌──────────────────────┬──────────────────────────────────┬─────────────────────────────────────────────────────┐                                                                   
  │                      │             Pydantic             │                     JSON Schema                     │                                                                   
  ├──────────────────────┼──────────────────────────────────┼─────────────────────────────────────────────────────┤                                                                   
  │ Descrições por campo │ Field(description=...)           │ Precisa adicionar "description" manualmente no dict │                                                                   
  ├──────────────────────┼──────────────────────────────────┼─────────────────────────────────────────────────────┤                                                                   
  │ Validação automática │ Sim (Pydantic valida os dados)   │ Não — é só estrutura, sem validação                 │                                                                   
  ├──────────────────────┼──────────────────────────────────┼─────────────────────────────────────────────────────┤                                                                   
  │ Valores padrão       │ Field(default=...)               │ Não suportado diretamente                           │                                                                   
  ├──────────────────────┼──────────────────────────────────┼─────────────────────────────────────────────────────┤                                                                   
  │ Literal / restrições │ Literal["celsius", "fahrenheit"] │ "enum": ["celsius", "fahrenheit"]                   │
  ├──────────────────────┼──────────────────────────────────┼─────────────────────────────────────────────────────┤                                                                   
  │ Legibilidade         │ Classe Python tipada             │ Dict verboso                                        │
  ├──────────────────────┼──────────────────────────────────┼─────────────────────────────────────────────────────┤                                                                   
  │ Integração com IDEs  │ Autocomplete, type checking      │ Nenhuma                                             │
  └──────────────────────┴──────────────────────────────────┴─────────────────────────────────────────────────────┘                                                                   

    Na prática: Pydantic é quase sempre preferível dentro de projetos Python puros. JSON Schema faz mais sentido quando o schema vem de fora do código.    
    
"""