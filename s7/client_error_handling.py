import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_error_handling.py")

    async with client:
        try:
            result = await client.call_tool("divide", {"a": 10, "b": 0})
            print("Result:", result.data)
        except Exception as e:
            print("Client error:", e)


if __name__ == "__main__":
    asyncio.run(main())
