from langgraph.graph.state import RunnableConfig
from langgraph.prebuilt.tool_node import ToolNode

from langchain_core.messages import AIMessage, ToolMessage

from examples.ex006_toolnode.state import State
from examples.ex006_toolnode.tools import TOOLS
from examples.ex006_toolnode.utils import load_llm

from examples.ex006_toolnode.tools import TOOLS, TOOLS_BY_NAME
from examples.ex006_toolnode.utils import load_llm

from pydantic import ValidationError

tool_node = ToolNode(tools=TOOLS)

def call_llm(state: State) -> State:
    print("> call llm")
    llm_with_tools = load_llm().bind_tools(TOOLS)
    result = llm_with_tools.invoke(state["messages"])
    return {"messages": [result]}


# def tool_node(state: State) -> State:
#     print("> tool node")
#     llm_response = state["messages"][-1]

#     if not isinstance(llm_response, AIMessage) or not getattr(llm_response, "tool_calls", None):
#         return state

#     tool_messages: list[ToolMessage] = []

#     # ✅ gera uma ToolMessage para CADA tool_call
#     for call in llm_response.tool_calls:
#         name, args, id_ = call["name"], call["args"], call["id"]

#         try:
#             content = TOOLS_BY_NAME[name].invoke(args)
#             status = "success"
#         except (KeyError, IndexError, TypeError, ValidationError, ValueError) as error:
#             content = f"Please, fix your mistakes: {error}"
#             status = "error"

#         tool_messages.append(ToolMessage(content=content, tool_call_id=id_, status=status))

#     # ✅ devolve todas as ToolMessages de uma vez
#     return {"messages": tool_messages}


# def tool_node(state: State) -> State:
#     print("> tool node")
#     llm_response = state["messages"][-1]

#     if not isinstance(llm_response, AIMessage) or not getattr(
#         llm_response, "tool_calls", None
#     ):
#         return state

#     call = llm_response.tool_calls[-1]
#     name, args, id_ = call["name"], call["args"], call["id"]

#     try:
#         content = TOOLS_BY_NAME[name].invoke(args)
#         status = "success"
#     except (KeyError, IndexError, TypeError, ValidationError, ValueError) as error:
#         content = f"Please, fix your mistakes: {error}"
#         status = "error"

#     tool_message = ToolMessage(content=content, tool_call_id=id_, status=status)

#     return {"messages": [tool_message]}
