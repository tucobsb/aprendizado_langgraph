from langchain.messages import ToolMessage

# Sent to model
message_content = "It was the best of times, it was the worst of times."

# Artifact available downstream
artifact = {"document_id": "doc_123", "page": 0}

tool_message = ToolMessage(
    content=message_content,
    tool_call_id="call_123",
    name="search_books",
    artifact=artifact,
)

"""
The artifact field stores supplementary data that won’t be sent to the model 
but can be accessed programmatically. This is useful for storing raw results, 
debugging information, or data for downstream processing without cluttering 
the model’s context.
"""