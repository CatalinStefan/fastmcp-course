import asyncio
import os
from dotenv import load_dotenv
from anthropic import AsyncAnthropic
from fastmcp.client import Client
from fastmcp.client.sampling import SamplingMessage, SamplingParams, RequestContext

load_dotenv()


anthropic = AsyncAnthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def _text_of(message: SamplingMessage) -> str:
    content = message.content
    if hasattr(content, "text"):
        return content.text
    return str(content)


def _pick_model(params: SamplingParams) -> str:
    model_pref = params.modelPreferences.hints[0].name
    return model_pref or "claude-sonnet-4-20250514"


async def sampling_handler(
    messages: list[SamplingMessage],
    params: SamplingParams,
    context: RequestContext,
) -> str:
    model = _pick_model(params)

    anthropic_messages = [
        {"role": m.role, "content": _text_of(m)}
        for m in messages
        if m.role in ("user", "assistant")
    ]

    system = params.systemPrompt
    temperature = params.temperature if params.temperature is not None else 0.5
    max_tokens = params.maxTokens

    print("CLIENT SAMPLING REQUEST")
    print("Model:", model)
    print("System prompt:", system)
    print("Temperature:", temperature)
    print("Max tokens:", max_tokens)
    print("Message count:", len(anthropic_messages))

    response = await anthropic.messages.create(
        model=model,
        system=system,
        messages=anthropic_messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )

    return "".join(
        block.text
        for block in response.content
        if getattr(block, "type", None) == "text"
    )


async def main():
    client = Client(
        "./server_sampling_handler.py",
        sampling_handler=sampling_handler,
    )

    async with client:
        result = await client.call_tool(
            "rewrite_text",
            {"text": "This feature is incomplete and may break."},
        )
        print("CLIENT RECEIVED RESULT:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
