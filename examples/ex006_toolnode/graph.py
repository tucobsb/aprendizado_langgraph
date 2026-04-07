from typing import Literal

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.constants import START, END
from langgraph.graph.state import CompiledStateGraph, StateGraph

from langgraph.prebuilt.tool_node import tools_condition

from examples.ex006_toolnode.nodes import call_llm, tool_node
from examples.ex006_toolnode.state import State


# def router(state: State) -> Literal["tool_node", "__end__"]:
#     print("> router")
#     llm_response = state["messages"][-1]

#     if getattr(llm_response, "tool_calls", None):
#         return "tool_node"
#     return "__end__"


def build_graph() -> CompiledStateGraph[State, None, State, State]:
    builder = StateGraph(State)

    builder.add_node("call_llm", call_llm)
    # builder.add_node("tool_node", tool_node)
    builder.add_node("tools", tool_node)

    builder.add_edge(START, "call_llm")
    # builder.add_conditional_edges("call_llm", router, ["tool_node", END])
    builder.add_conditional_edges("call_llm", tools_condition, ["tools", END])
    # builder.add_edge("tool_node", "call_llm")
    builder.add_edge("tools", "call_llm")

    return builder.compile(checkpointer=InMemorySaver())
