import asyncio
from fastmcp import Client


async def main():
    client = Client("http://127.0.0.1:8000/mcp")

    try:
        async with client:
            await client.call_tool("protected_tool", {})
    except Exception:
        print("Call without token failed")

    client_with_token = Client(
        "http://127.0.0.1:8000/mcp",
        auth="dev-token-123",
    )

    async with client_with_token:
        result = await client_with_token.call_tool("protected_tool", {})
        print("Call with token succeeded")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
