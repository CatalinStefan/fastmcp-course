import asyncio
from fastmcp.client import Client
from fastmcp.exceptions import ToolError


async def main():
    client = Client("./server_filtering.py")

    async with client:
        tools = await client.list_tools()
        print([tool.name for tool in tools])

        print((await client.call_tool("status", {})).data)

        try:
            await client.call_tool("delete_all", {})
        except ToolError as e:
            print(f"client saw error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
