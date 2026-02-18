import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_response_modification.py")

    async with client:
        result = await client.call_tool("compute", {"x": 4})
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
