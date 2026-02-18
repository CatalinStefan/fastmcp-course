import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_timing.py")

    async with client:
        result = await client.call_tool("slow_multiply", {"a": 3, "b": 4})
        print("Client received:", result.data)


if __name__ == "__main__":
    asyncio.run(main())
