import asyncio
from fastmcp import Client


async def main():
    async with Client("./server_filesystem_provider.py") as client:
        result1 = await client.call_tool("add", {"a": 2, "b": 3})
        print(result1.data)

        result2 = await client.call_tool("health_check", {})
        print(result2.data)

        result3 = await client.call_tool("server_identity", {})
        print(result3.data)


if __name__ == "__main__":
    asyncio.run(main())
