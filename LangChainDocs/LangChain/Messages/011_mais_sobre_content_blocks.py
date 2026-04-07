# https://docs.langchain.com/oss/python/langchain/messages#standard-content-blocks
from langchain.messages import AIMessage
from rich import print

# Modelo Anthropic
message = AIMessage(
    content=[
        {"type": "thinking", "thinking": "...", "signature": "WaUjzkyp..."},
        {"type": "text", "text": "..."},
    ],
    response_metadata={"model_provider": "anthropic"}
)
print(message.content_blocks)
print("**************************")

# Modelo OpenAI
message = AIMessage(
    content=[
        {
            "type": "reasoning",
            "id": "rs_abc123",
            "summary": [
                {"type": "summary_text", "text": "summary 1"},
                {"type": "summary_text", "text": "summary 2"},
            ],
        },
        {"type": "text", "text": "...", "id": "msg_abc123"},
    ],
    response_metadata={"model_provider": "openai"}
)
print(message.content_blocks)
print("**************************")


# NOTA: content_blocks normaliza completamente apenas tipos comuns (text, image).
# Para thinking/reasoning — recursos recentes e específicos de provedor — a
# normalização ainda é parcial: ambos viram type "reasoning", mas Anthropic usa
# `extras` para metadados e OpenAI usa `id`, além de expandir o summary em blocos
# separados.
#
# Mesmo assim, content_blocks ainda é preferível a content puro: garante type
# consistente ("reasoning" em ambos) e uma estrutura mais próxima do padrão,
# reduzindo o trabalho de normalização manual ao comparar entre provedores.


