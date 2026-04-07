from langchain.tools import tool, ToolRuntime

@tool
def get_weather(city: str, runtime: ToolRuntime) -> str:
    """Get weather for a given city."""
    writer = runtime.stream_writer

    # Stream custom updates as the tool executes
    writer(f"Looking up data for city: {city}")
    writer(f"Acquired data for city: {city}")

    return f"It's always sunny in {city}!"


# Stream real-time updates from tools during execution. 
# This is useful for providing progress feedback to users during long-running operations.

# If you use runtime.stream_writer inside your tool, the tool must be invoked within a LangGraph execution context