from langchain.chat_models import init_chat_model
from langchain.messages import AIMessage, HumanMessage, SystemMessage, AIMessageChunk
from rich import print

model = init_chat_model(
    model="Qwen/Qwen2.5-14B-Instruct-AWQ",
    model_provider="openai",
    base_url="http://localhost:8010/v1",

    # model="gpt-4o-mini",
    # model_provider="openai"        
)

list_of_inputs = [
    "Why do parrots have colorful feathers?",
    "How do airplanes fly?",
    "What is quantum computing?"
]

responses = model.batch(list_of_inputs)
for response in responses:
    print(response)


# for response in model.batch_as_completed(list_of_inputs):
#     print(response)


# # Batch with max concurrency
# model.batch(
#     list_of_inputs,
#     config={
#         'max_concurrency': 5,  # Limit to 5 parallel calls
#     }
# )