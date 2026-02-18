import asyncio
from dotenv import load_dotenv

from fastmcp import Client
from fastmcp.client.sampling.handlers.anthropic import AnthropicSamplingHandler

load_dotenv()


async def main():
    client = Client(
        "./server_multi_turn.py",
        sampling_handler=AnthropicSamplingHandler(
            default_model="claude-sonnet-4-20250514",
        ),
    )

    async with client:
        result = await client.call_tool(
            "answer_with_context",
            {"question": "How should I structure my FastMCP server?"},
        )

        print("Client received:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
