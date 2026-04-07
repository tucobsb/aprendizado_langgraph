# https://docs.langchain.com/oss/python/langchain/models#advanced-streaming-topics:streaming-events

import asyncio
from langchain.chat_models import init_chat_model

model = init_chat_model("gpt-4o-mini")


async def main():
    async for event in model.astream_events("Hello"):

        if event["event"] == "on_chat_model_start":
            print(f"Input: {event['data']['input']}")

        elif event["event"] == "on_chat_model_stream":
            print(f"Token: {event['data']['chunk'].text}")

        elif event["event"] == "on_chat_model_end":
            print(f"Full message: {event['data']['output'].text}")

        else:
            pass


asyncio.run(main())
