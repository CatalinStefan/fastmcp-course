import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_logging.py")

    async with client:
        result = await client.call_tool("add", {"a": 2, "b": 3})
        print("Client received:", result.data)


if __name__ == "__main__":
    asyncio.run(main())
