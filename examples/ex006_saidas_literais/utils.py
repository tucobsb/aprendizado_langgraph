from langchain.chat_models import BaseChatModel, init_chat_model


def load_llm() -> BaseChatModel:
    # return init_chat_model("ollama:gpt-oss:20b", base_url="http://127.0.0.1:11434")
    return init_chat_model(
                model="Qwen/Qwen2.5-14B-Instruct-AWQ",
                model_provider="openai",
                base_url="http://localhost:8010/v1",  
                api_key="local",
                temperature=0.3,
            )

