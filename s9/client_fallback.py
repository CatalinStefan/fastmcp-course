import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_fallback.py")

    async with client:
        result = await client.call_tool("explain_fallback", {})
        print("Client received:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
