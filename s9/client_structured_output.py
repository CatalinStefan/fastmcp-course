import asyncio
from dotenv import load_dotenv

from fastmcp import Client
from fastmcp.client.sampling.handlers.anthropic import AnthropicSamplingHandler

load_dotenv()


async def main():
    client = Client(
        "./server_structured_output.py",
        sampling_handler=AnthropicSamplingHandler(
            default_model="claude-sonnet-4-20250514",
        ),
    )

    async with client:
        result = await client.call_tool(
            "summarize_topic",
            {"topic": "FastMCP structured output"},
        )

        print("Client received structured data:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
