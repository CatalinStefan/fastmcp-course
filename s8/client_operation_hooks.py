import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_operation_hooks.py")

    async with client:
        await client.list_tools()
        await client.call_tool("add", {"a": 2, "b": 3})
        await client.list_resources()
        await client.read_resource("demo://data")
        await client.list_prompts()
        await client.get_prompt("demo_prompt")


if __name__ == "__main__":
    asyncio.run(main())
