import asyncio
from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel, set_tracing_disabled
from labs.lab02_agents_guided.tools import FAQ_retrieval

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

agent = Agent(
    name="FAQTester",
    instructions="Call FAQ_retrieval exactly once.",
    model=OpenAIChatCompletionsModel(
        model="qwen2.5:7b",
        openai_client=client
    ),
    tools=[FAQ_retrieval],
    tool_use_behavior="stop_on_first_tool"
)

async def main():
    result = await Runner.run(
        agent,
        "Show me the customer support FAQ.",
        max_turns=5
    )

    print(result.final_output)
    print("Events:", [item.type for item in result.new_items])

    assert "Q1:" in result.final_output
    assert "Q10:" in result.final_output
    print("FAQ RETRIEVAL: PASS")

asyncio.run(main())