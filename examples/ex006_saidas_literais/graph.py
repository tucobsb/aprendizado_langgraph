from typing import Literal

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.constants import END, START
from langgraph.graph.state import CompiledStateGraph, StateGraph

from .nodes import (
    call_llm,
    count_resume_chars,
    summarize_in_two_words,
    _debug_state
)
from .state import State


def route_after_analysis(state: State) -> Literal["count_resume_chars", "summarize_in_two_words"]:
    print("> call router")
    _debug_state(state)    
    if state["analise"].politica:
        return "count_resume_chars"
    return "summarize_in_two_words"


def build_graph() -> CompiledStateGraph[State, None, State, State]:
    builder = StateGraph(State)

    builder.add_node("call_llm", call_llm)
    builder.add_node("count_resume_chars", count_resume_chars)
    builder.add_node("summarize_in_two_words", summarize_in_two_words)
    builder.add_edge(START, "call_llm")
    builder.add_conditional_edges(
        "call_llm",
        route_after_analysis,
        ["count_resume_chars", "summarize_in_two_words"],
    )
    builder.add_edge("count_resume_chars", END)
    builder.add_edge("summarize_in_two_words", END)

    return builder.compile(checkpointer=InMemorySaver())
