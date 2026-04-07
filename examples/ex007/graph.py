import json
from typing import Any, Literal
from uuid import uuid4

from langchain_core.messages import AIMessage, ToolMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.constants import START
from langgraph.graph.state import CompiledStateGraph, RunnableConfig, StateGraph
from pydantic import ValidationError
from rich import print

# from examples.ex007.state import State
# from examples.ex007.tools import TOOLS, TOOLS_BY_NAME
# from examples.ex007.utils import load_llm

from state import State
from tools import TOOLS, TOOLS_BY_NAME
from utils import load_llm


def call_llm(state: State, config: RunnableConfig) -> State:
    print("> call llm")
    user_type = config.get("configurable", {}).get("user_type")
    # model_provider = "ollama" if user_type == "plus" else "ollama"  # noqa: RUF034
    # model = "gpt-oss:20b" if user_type == "plus" else "qwen3-coder:30b"
    model_provider = "openai" if user_type == "plus" else "openai"  
    model = "Qwen/Qwen2.5-14B-Instruct-AWQ" if user_type == "plus" else "Qwen/Qwen2.5-14B-Instruct-AWQ"

    llm_with_tools = load_llm().bind_tools(TOOLS)
    llm_with_config = llm_with_tools.with_config(
        config={
            "configurable": {
                "model": model,
                "model_provider": model_provider,
            }
        }
    )

    print(llm_with_config.temperature)

    result = llm_with_config.invoke(
        state["messages"],
    )

    return {"messages": [result]}


# def tool_node(state: State) -> State:
#     print("> tool node")
#     llm_response = state["messages"][-1]
#
#     if not isinstance(llm_response, AIMessage) or not getattr(
#         llm_response, "tool_calls", None
#     ):
#         return state
#
#     call = llm_response.tool_calls[-1]
#     name, args, id_ = call["name"], call["args"], call["id"]
#
#     try:
#         content = TOOLS_BY_NAME[name].invoke(args)
#         status = "success"
#     except (KeyError, IndexError, TypeError, ValidationError, ValueError) as error:
#         content = f"Please, fix your mistakes: {error}"
#         status = "error"
#
#     tool_message = ToolMessage(content=content, tool_call_id=id_, status=status)
#
#     return {"messages": [tool_message]}
#
#
# def router(state: State) -> Literal["tool_node", "__end__"]:
#     print("> router")
#     llm_response = state["messages"][-1]
#
#     if getattr(llm_response, "tool_calls", None):
#         return "tool_node"
#     return "__end__"


def _message_content_to_text(message: AIMessage) -> str:
    content = message.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts: list[str] = []
        for item in content:
            if isinstance(item, str):
                text_parts.append(item)
                continue

            if isinstance(item, dict):
                text = item.get("text")
                if isinstance(text, str):
                    text_parts.append(text)

        return "\n".join(text_parts)

    return ""


def _extract_text_tool_call(message: AIMessage) -> dict[str, Any] | None:
    content = _message_content_to_text(message)
    decoder = json.JSONDecoder()
    search_from = 0

    while True:
        start_index = content.find("{", search_from)
        if start_index == -1:
            return None

        try:
            payload, _ = decoder.raw_decode(content[start_index:])
        except json.JSONDecodeError:
            search_from = start_index + 1
            continue

        if (
            isinstance(payload, dict)
            and isinstance(payload.get("name"), str)
            and isinstance(payload.get("arguments"), dict)
        ):
            return {
                "name": payload["name"],
                "args": payload["arguments"],
                "id": payload.get("id") or f"tool_call_{uuid4().hex}",
                "type": "tool_call",
                "source": "text",
            }

        search_from = start_index + 1


def _get_tool_call(message: AIMessage) -> dict[str, Any] | None:
    if getattr(message, "tool_calls", None):
        return {**message.tool_calls[-1], "source": "structured"}

    return _extract_text_tool_call(message)


def tool_node(state: State) -> State:
    print("> tool node")
    llm_response = state["messages"][-1]

    if not isinstance(llm_response, AIMessage):
        return state

    call = _get_tool_call(llm_response)
    if not call:
        return state

    name, args, id_ = call["name"], call["args"], call["id"]

    try:
        content = TOOLS_BY_NAME[name].invoke(args)
        status = "success"
    except (KeyError, IndexError, TypeError, ValidationError, ValueError) as error:
        content = f"Please, fix your mistakes: {error}"
        status = "error"

    tool_content = content if isinstance(content, str) else str(content)
    tool_message = ToolMessage(content=tool_content, tool_call_id=id_, status=status)

    if call["source"] == "structured":
        return {"messages": [tool_message]}

    synthetic_tool_call_message = AIMessage(
        content="",
        tool_calls=[
            {
                "name": name,
                "args": args,
                "id": id_,
                "type": "tool_call",
            }
        ],
    )
    return {"messages": [synthetic_tool_call_message, tool_message]}


def router(state: State) -> Literal["tool_node", "__end__"]:
    print("> router")
    llm_response = state["messages"][-1]

    if isinstance(llm_response, AIMessage) and _get_tool_call(llm_response):
        return "tool_node"
    return "__end__"


def build_graph() -> CompiledStateGraph[State, None, State, State]:
    builder = StateGraph(State)

    builder.add_node("call_llm", call_llm)
    builder.add_node("tool_node", tool_node)

    builder.add_edge(START, "call_llm")
    builder.add_conditional_edges("call_llm", router, ["tool_node", "__end__"])
    builder.add_edge("tool_node", "call_llm")

    return builder.compile(checkpointer=InMemorySaver())
