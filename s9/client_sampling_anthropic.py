import asyncio
import os
from dotenv import load_dotenv
from fastmcp import Client
from fastmcp.client.sampling import SamplingMessage, SamplingParams, RequestContext
from anthropic import AsyncAnthropic


load_dotenv()


anthropic = AsyncAnthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


async def sampling_handler(
    messages: list[SamplingMessage],
    params: SamplingParams,
    context: RequestContext,
) -> str:
    anthropic_messages = [
        {"role": msg.role, "content": msg.content.text} for msg in messages
    ]

    print(f"anthropic messages: {anthropic_messages}")

    response = await anthropic.messages.create(
        model="claude-sonnet-4-20250514",
        messages=anthropic_messages,
        max_tokens=params.maxTokens or 512,
    )

    return "".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    )


async def main():
    client = Client(
        "./server_sampling.py",
        sampling_handler=sampling_handler,
    )

    async with client:
        result = await client.call_tool("sample_text", {})
        print("Client received:\n", result.data)


if __name__ == "__main__":
    asyncio.run(main())
