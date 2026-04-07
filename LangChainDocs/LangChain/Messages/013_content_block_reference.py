
# =============================================================================
# LANGCHAIN - CONTENT BLOCK REFERENCE
# https://docs.langchain.com/oss/python/langchain/messages#content-block-reference
# =============================================================================
#
# Content blocks são representados como uma lista de dicionários tipados.
# Cada item deve seguir um dos tipos abaixo:
#
# -----------------------------------------------------------------------------
# CoreTextContentBlock
# Purpose: Standard text output
#   - type (str, required): Always "text"
#   - text (str, required): The text content
#   - annotations (list[object]): List of annotations for the text
#   - extras (object): Additional provider-specific data
#
# Example:
#   {"type": "text", "text": "Hello world", "annotations": []}
#
# -----------------------------------------------------------------------------
# ReasoningContentBlock
# Purpose: Model reasoning steps
#   - type (str, required): Always "reasoning"
#   - reasoning (str): The reasoning content
#   - extras (object): Additional provider-specific data
#
# Example:
#   {"type": "reasoning", "reasoning": "The user is asking about...", "extras": {"signature": "abc123"}}
#
# -----------------------------------------------------------------------------
# MultimodalImageContentBlock
# Purpose: Image data
#   - type (str, required): Always "image"
#   - url (str): URL pointing to the image location
#   - base64 (str): Base64-encoded image data
#   - id (str): Unique identifier for this content block
#   - mime_type (str): Image MIME type (e.g., image/jpeg, image/png). Required for base64 data
#
# -----------------------------------------------------------------------------
# AudioContentBlock
# Purpose: Audio data
#   - type (str, required): Always "audio"
#   - url (str): URL pointing to the audio location
#   - base64 (str): Base64-encoded audio data
#   - id (str): Unique identifier for this content block
#   - mime_type (str): Audio MIME type (e.g., audio/mpeg, audio/wav). Required for base64 data
#
# -----------------------------------------------------------------------------
# VideoContentBlock
# Purpose: Video data
#   - type (str, required): Always "video"
#   - url (str): URL pointing to the video location
#   - base64 (str): Base64-encoded video data
#   - id (str): Unique identifier for this content block
#   - mime_type (str): Video MIME type (e.g., video/mp4, video/webm). Required for base64 data
#
# -----------------------------------------------------------------------------
# FileContentBlock
# Purpose: Generic files (PDF, etc.)
#   - type (str, required): Always "file"
#   - url (str): URL pointing to the file location
#   - base64 (str): Base64-encoded file data
#   - id (str): Unique identifier for this content block
#   - mime_type (str): File MIME type (e.g., application/pdf). Required for base64 data
#
# -----------------------------------------------------------------------------
# PlainTextContentBlock
# Purpose: Document text (.txt, .md)
#   - type (str, required): Always "text-plain"
#   - text (str): The text content
#   - mime_type (str): MIME type of the text (e.g., text/plain, text/markdown)
#
# -----------------------------------------------------------------------------
# ToolCall
# Purpose: Function calls
#   - type (str, required): Always "tool_call"
#   - name (str, required): Name of the tool to call
#   - args (object, required): Arguments to pass to the tool
#   - id (str, required): Unique identifier for this tool call
#
# Example:
#   {"type": "tool_call", "name": "search", "args": {"query": "weather"}, "id": "call_123"}
#
# -----------------------------------------------------------------------------
# ToolCallChunk
# Purpose: Streaming tool call fragments
#   - type (str, required): Always "tool_call_chunk"
#   - name (str): Name of the tool being called
#   - args (str): Partial tool arguments (may be incomplete JSON)
#   - id (str): Tool call identifier
#   - index (number | string): Position of this chunk in the stream
#
# -----------------------------------------------------------------------------
# InvalidToolCall
# Purpose: Malformed calls, intended to catch JSON parsing errors
#   - type (str, required): Always "invalid_tool_call"
#   - name (str): Name of the tool that failed to be called
#   - args (object): Arguments to pass to the tool
#   - error (str): Description of what went wrong
#
# -----------------------------------------------------------------------------
# ServerToolCall
# Purpose: Tool call that is executed server-side
#   - type (str, required): Always "server_tool_call"
#   - id (str, required): An identifier associated with the tool call
#   - name (str, required): The name of the tool to be called
#   - args (str, required): Partial tool arguments (may be incomplete JSON)
#
# -----------------------------------------------------------------------------
# ServerToolCallChunk
# Purpose: Streaming server-side tool call fragments
#   - type (str, required): Always "server_tool_call_chunk"
#   - id (str): An identifier associated with the tool call
#   - name (str): Name of the tool being called
#   - args (str): Partial tool arguments (may be incomplete JSON)
#   - index (number | string): Position of this chunk in the stream
#
# -----------------------------------------------------------------------------
# ServerToolResult
# Purpose: Search results
#   - type (str, required): Always "server_tool_result"
#   - tool_call_id (str, required): Identifier of the corresponding server tool call
#   - id (str): Identifier associated with the server tool result
#   - status (str, required): Execution status. "success" or "error"
#   - output: Output of the executed tool
#
# -----------------------------------------------------------------------------
# NonStandardContentBlock (Provider-Specific)
# Purpose: Provider-specific escape hatch
#   - type (str, required): Always "non_standard"
#   - value (object, required): Provider-specific data structure
#   Usage: For experimental or provider-unique features
#
# =============================================================================