import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_access.py")

    async with client:
        result = await client.call_tool("summarize_app", {})
        print()
        print("---------- TOOL OUTPUT ----------")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
