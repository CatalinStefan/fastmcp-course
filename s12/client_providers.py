import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_providers.py")

    async with client:
        tools = await client.list_tools()
        print("Tools visible to client:")
        for tool in tools:
            print(tool.name)

        add_result = await client.call_tool(
            "add",
            {"a": 2, "b": 3},
        )
        print("\nadd result:")
        print(add_result.data)

        square_result = await client.call_tool(
            "square",
            {"x": 4},
        )
        print("\nsquare result:")
        print(square_result.data)


if __name__ == "__main__":
    asyncio.run(main())
