import asyncio
from fastmcp import Client


async def main():
    async with Client("./server_custom_provider.py") as client:
        tools = await client.list_tools()

        for tool in tools:
            print(f"Tool: {tool}\n")

        result = await client.call_tool(
            "add",
            {"a": 2, "b": 3},
        )
        print(result.data)

        result = await client.call_tool(
            "multiply",
            {"a": 4, "b": 5},
        )
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
