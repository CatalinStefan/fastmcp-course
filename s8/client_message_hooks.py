import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_message_hooks.py")

    async with client:
        result = await client.call_tool("echo", {"text": "hello"})
        print("Client received:", result.data)
        await asyncio.sleep(0.2)


if __name__ == "__main__":
    asyncio.run(main())
