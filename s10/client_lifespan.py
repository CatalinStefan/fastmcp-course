import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_lifespan.py")

    async with client:
        first = await client.call_tool("get_server_state", {})
        print("First call:")
        print(first.data)

        second = await client.call_tool("get_server_state", {})
        print("\nSecond call:")
        print(second.data)

        print("\nRequesting server shutdown")
        await client.call_tool("shutdown_server", {})


if __name__ == "__main__":
    asyncio.run(main())
