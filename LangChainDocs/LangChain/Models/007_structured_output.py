from dataclasses import dataclass
from pydantic import BaseModel, Field
from typing import TypedDict
from langchain.chat_models import init_chat_model
from rich import print

class Movie(BaseModel):
    """A movie with details."""
    title: str = Field(description="The title of the movie")
    year: int = Field(description="The year the movie was released")
    director: str = Field(description="The director of the movie")
    rating: float = Field(description="The movie's rating out of 10")

# # Posso usar TypedDict também. 
# # Nesse caso, a saída vem como um dicionário e não como um objeto.
# # Usa pydantic é melhor, pois ele já faz a validação.
# class Movie(TypedDict):
#     """A movie with details."""
#     title: str
#     year: int
#     director: str 
#     rating: float 

# # Posso usar dataclass também. 
# # Nesse caso, a saída também vem como um dicionário e não como um objeto.
# @dataclass
# class Movie():  
#     title: str
#     year: int
#     director: str 
#     rating: float 

model = init_chat_model(
    # model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    # model_provider="openai",
    # base_url="http://localhost:8010/v1", 
    # timeout = 10, 

    model="gpt-4o-mini",
        
)

model_with_structure = model.with_structured_output(Movie)
# model_with_structure = model.with_structured_output(Movie, include_raw=True) # Para o retorno ser a resposta bruta do modelo e o objeto estruturado.

# response = model_with_structure.invoke("Provide details about the movie Inception")
response = model_with_structure.invoke("Me dê detalhes do filme Paracatu que foi lançado em 2018, cujo diretor era Fabrício Freitas e cujo rating era 9.78.")
print(response)  # Movie(title="Inception", year=2010, director="Christopher Nolan", rating=8.8)
