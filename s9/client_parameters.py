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

    response = await anthropic.messages.create(
        model=params.modelPreferences.hints[0].name,
        messages=anthropic_messages,
        system=params.systemPrompt,
        max_tokens=params.maxTokens or 1024,
        temperature=params.temperature,
        stop_sequences=params.stopSequences,
    )

    return "".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    )


async def main():
    client = Client(
        "./server_parameters.py",
        sampling_handler=sampling_handler,
    )

    async with client:
        result = await client.call_tool("sample_text", {})
        print("Client received:\n", result.data)


if __name__ == "__main__":
    asyncio.run(main())
