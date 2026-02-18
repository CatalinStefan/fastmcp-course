import asyncio
from fastmcp.client import Client
from fastmcp.exceptions import ToolError


async def main():
    client = Client("./server_error_handling.py")

    async with client:
        print((await client.call_tool("divide", {"a": 10, "b": 2})).data)

        try:
            await client.call_tool("divide", {"a": 10, "b": 0})
        except ToolError as e:
            print(f"client saw error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
