import asyncio
from fastmcp.client import Client
from fastmcp.exceptions import ToolError


async def main():
    client = Client("./server_constructor.py")

    async with client:
        ok = await client.call_tool("status", {})
        print(ok.data)

        try:
            await client.call_tool("reset_database", {})
        except ToolError as e:
            print(f"client saw error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
