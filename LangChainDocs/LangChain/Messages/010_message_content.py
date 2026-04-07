
# https://docs.langchain.com/oss/python/langchain/messages#message-content
from langchain.messages import HumanMessage
from rich import print
# String content
human_message = HumanMessage("Hello, how are you?")

# Provider-native format (e.g., OpenAI)
human_message = HumanMessage(content=[
    {"type": "text", "text": "Hello, how are you?"},
    {"type": "image_url", "image_url": {"url": "https://example.com/image.jpg"}}
])

print(human_message.content)
print(human_message.content_blocks)
print("****************************************")

# Provider-native format (e.g., Anthropic)
human_message = HumanMessage(content=[
    {"type": "text", "text": "Hello, how are you?"},
    {"type": "image", "source": {"type": "url", "url": "https://example.com/image.jpg"}}
])
print(human_message.content_blocks)
print(human_message.content_blocks)
print("****************************************")

# List of standard content blocks 
# Usado quando queremos passar o mesmo conteúdo independentemente de provedor.
human_message = HumanMessage(content_blocks=[
    {"type": "text", "text": "Hello, how are you?"},
    {"type": "image", "url": "https://example.com/image.jpg"},
])

print(human_message.content)
print(human_message.content_blocks)
print("****************************************")

# ============================================================
# DIFERENÇA ENTRE content E content_blocks (LangChain)
# ============================================================
#
# content:
#   - Campo padrão/histórico do LangChain.
#   - Aceita string simples ou lista no formato NATIVO do provedor.
#   - Quando lista, é acoplado ao provedor (ex: OpenAI usa "image_url",
#     Anthropic usa outro formato). Você gerencia a conversão.
#
# content_blocks:
#   - Campo mais recente e AGNÓSTICO de provedor.
#   - Usa formato padronizado: {"type": "image", "url": "..."}
#   - O LangChain converte automaticamente para o formato do provedor.
#   - Preferível para conteúdo multimodal portável entre modelos.
#
# QUANDO USAR:
#   - Texto simples           → content="Hello"
#   - Multimodal + portável   → content_blocks=[...]
#   - Formato específico      → content=[...] (somente se necessário)
# ============================================================

# NOTA: o `id` aparece apenas no formato OpenAI porque a conversão image_url → image
# é profunda (tipo e estrutura mudam), exigindo rastreamento interno pelo LangChain.
# No formato Anthropic, o tipo já é `image` (próximo do padrão), então a conversão
# é simples e nenhum `id` é gerado.

