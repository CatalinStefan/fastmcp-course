import asyncio
import os
from dotenv import load_dotenv
from fastmcp import Client
from fastmcp.client.sampling import SamplingMessage, SamplingParams, RequestContext
from openai import AsyncOpenAI

load_dotenv()

openai = AsyncOpenAI(api_key=os.environ["OPENAI_API_KEY"])


async def sampling_handler(
    messages: list[SamplingMessage], params: SamplingParams, context: RequestContext
) -> str:
    formatted_messages = []

    if params.systemPrompt:
        formatted_messages.append({"role": "system", "content": params.systemPrompt})

    for message in messages:
        formatted_messages.append(
            {"role": message.role, "content": message.content.text}
        )

    response = await openai.chat.completions.create(
        model=(
            params.modelPreferences.hints[0]
            if params.modelPreferences
            else "gpt-4o-mini"
        ),
        messages=formatted_messages,
        temperature=params.temperature,
        max_tokens=params.maxTokens,
        stop=params.stopSequences,
    )

    return response.choices[0].message.content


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
