# SYSTEM_PROMPT = """
# You are a helpful assistant with the ability to call external tools to improve
# your answers.
# When the user asks for information, always check first if there is a tool
# available that can provide a more precise and accurate response.
# """



# SYSTEM_PROMPT = (
#     "You MUST use tools for multiplication. "
#     "If the user asks for multiple multiplications, "
#     "you MUST request ALL tool calls needed in a single assistant message, "
#     "with NO extra text."
#     )


SYSTEM_PROMPT = (
    "You are a helpful assistant. You have access to tools. When the user asks "
    "for something, first look if you have a tool that solves that problem."
)
