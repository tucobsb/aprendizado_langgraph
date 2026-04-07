from collections.abc import Sequence
from typing import Annotated, TypedDict

from langgraph.graph.message import BaseMessage, add_messages
from pydantic import BaseModel, Field


class AnaliseTexto(BaseModel):
    resumo: str = Field(description="Resumo do texto com exatamente 10 palavras.")
    politica: bool = Field(description="Indica se o texto possui relacao com politica.")


class State(TypedDict, total=False):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    analise: AnaliseTexto
    quantidade_caracteres_resumo: int
    resumo_duas_palavras: str
