from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel, set_tracing_disabled

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def get_local_model():
    return OpenAIChatCompletionsModel(
        model="qwen2.5:7b",
        openai_client=client
    )