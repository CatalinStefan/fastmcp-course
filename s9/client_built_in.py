import asyncio
import random
from dotenv import load_dotenv

from fastmcp import Client
from fastmcp.client.sampling.handlers.anthropic import AnthropicSamplingHandler
from fastmcp.client.sampling.handlers.openai import OpenAISamplingHandler

load_dotenv()


def choose_handler():
    choices = [
        (
            "Anthropic",
            AnthropicSamplingHandler(
                default_model="claude-sonnet-4-20250514",
            ),
        ),
        (
            "OpenAI",
            OpenAISamplingHandler(
                default_model="gpt-4o",
            ),
        ),
    ]
    return random.choice(choices)


async def main():
    handler_name, handler = choose_handler()

    client = Client(
        "./server_sampling.py",
        sampling_handler=handler,
    )

    print(f"-------------- Selected handler: {handler_name}")

    async with client:
        result = await client.call_tool("sample_text", {})
        print("Client received:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
