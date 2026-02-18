import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_dependencies.py")

    async with client:
        result = await client.call_tool(
            "describe_environment",
            {"query": "Where am I running?"},
        )

        print("Client received:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
