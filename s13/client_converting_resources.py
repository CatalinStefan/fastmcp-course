import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_converting_resources.py")

    async with client:
        tools = await client.list_tools()
        print("Client: Available tools:")
        for tool in tools:
            print(f"Client: {tool.name}")

        list_result = await client.call_tool(
            "list_resources",
            {},
        )
        print("\nClient: list_resources result:")
        print(f"Client: {list_result.data}")

        config_result = await client.call_tool(
            "read_resource",
            {"uri": "config://app"},
        )
        print("\nClient: config resource:")
        print(f"Client: {config_result.data}")

        user_result = await client.call_tool(
            "read_resource",
            {"uri": "user://42/profile"},
        )
        print("\nClient: user profile resource:")
        print(f"Client: {user_result.data}")


if __name__ == "__main__":
    asyncio.run(main())
