import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_request_modification.py")

    async with client:
        result = await client.call_tool("multiply", {"a": 5})
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
