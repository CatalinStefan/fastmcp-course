import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_metadata.py")

    async with client:
        print((await client.call_tool("ping", {})).data)
        print((await client.call_tool("generate_report", {})).data)


if __name__ == "__main__":
    asyncio.run(main())
