import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_transport.py")

    async with client:
        result = await client.call_tool("generate_report", {})
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
