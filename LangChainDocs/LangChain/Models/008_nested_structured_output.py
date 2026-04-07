from pydantic import BaseModel, Field
from typing import TypedDict
from langchain.chat_models import init_chat_model
from rich import print

class Actor(BaseModel):
    name: str
    role: str

class MovieDetails(BaseModel):
    title: str
    year: int
    cast: list[Actor]
    genres: list[str]
    budget: float | None = Field(None, description="Budget in millions USD")

model = init_chat_model("gpt-4o-mini")

model_with_structure = model.with_structured_output(MovieDetails)
response = model_with_structure.invoke("Provide details about the movie Inception")
print(response)  

# casts = response.cast
# for cast in casts:
#     print(cast.name)

