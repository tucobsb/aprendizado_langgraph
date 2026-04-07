from openai import OpenAI
import json

client = OpenAI(base_url="http://localhost:8010/v1", api_key="local")

def multiply(a: float, b: float) -> float:
    return a * b

tools = [{
  "type": "function",
  "function": {
    "name": "multiply",
    "description": "Multiply a * b and returns the result",
    "parameters": {
      "type": "object",
      "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
      "required": ["a", "b"]
    }
  }
}]

messages = [
  {"role":"system","content":"Use tools for multiplication. After the tool result, answer with only the numeric result."},
  {"role":"user","content":"Calcule 1.13 * 2.31 usando a ferramenta."}
]

# 1) modelo pede tool
resp1 = client.chat.completions.create(
  model="Qwen/Qwen2.5-14B-Instruct-AWQ",
  messages=messages,
  tools=tools,
  tool_choice={"type":"function","function":{"name":"multiply"}},
  extra_body={"rag": False},
)

tool_call = resp1.choices[0].message.tool_calls[0]
args = json.loads(tool_call.function.arguments)

# 2) executa tool localmente
result = multiply(args["a"], args["b"])

# 3) devolve tool result para o modelo
messages.append({
  "role": "assistant",
  "tool_calls": [{
    "id": tool_call.id,
    "type": "function",
    "function": {"name": tool_call.function.name, "arguments": tool_call.function.arguments}
  }]
})
messages.append({
  "role": "tool",
  "tool_call_id": tool_call.id,
  "content": str(result)
})

resp2 = client.chat.completions.create(
  model="Qwen/Qwen2.5-14B-Instruct-AWQ",
  messages=messages,
  extra_body={"rag": False},
)

print(resp2.choices[0].message.content)  # 2.6103