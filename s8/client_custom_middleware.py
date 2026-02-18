import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_custom_middleware.py")

    async with client:
        result = await client.call_tool("square", {"x": 4})
        print("Client received:", result.data)


if __name__ == "__main__":
    asyncio.run(main())
