from langgraph.prebuilt import ToolNode
from langchain.tools import  tool

@tool
def tools_01(query: str) -> str:
    """Generic tool"""
    return f"Results for: {query}"

@tool
def tools_02(expression: str) -> str:
    """Generic tool"""
    return str(eval(expression))

tools = [tools_01, tools_02]

# Default: catch invocation errors, re-raise execution errors
tool_node = ToolNode(tools)

# Catch all errors and return error message to LLM
tool_node = ToolNode(tools, handle_tool_errors=True)

# Custom error message
tool_node = ToolNode(tools, handle_tool_errors="Something went wrong, please try again.")

# Custom error handler
def handle_error(e: ValueError) -> str:
    return f"Invalid input: {e}"

tool_node = ToolNode(tools, handle_tool_errors=handle_error)

# Only catch specific exception types
tool_node = ToolNode(tools, handle_tool_errors=(ValueError, TypeError))