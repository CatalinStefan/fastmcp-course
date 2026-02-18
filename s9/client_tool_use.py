import asyncio
import os
from dotenv import load_dotenv

from fastmcp import Client
from fastmcp.client.sampling.handlers.anthropic import AnthropicSamplingHandler

load_dotenv()


async def main():
    client = Client(
        "./server_tool_use.py",
        sampling_handler=AnthropicSamplingHandler(
            default_model="claude-sonnet-4-20250514",
        ),
    )

    async with client:
        result = await client.call_tool(
            "build_quote",
            {"sku": "SKU-100", "destination_country": "Spain"},
        )
        print("Client received:\n", result.data)


if __name__ == "__main__":
    asyncio.run(main())
