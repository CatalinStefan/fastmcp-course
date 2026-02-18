import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_visibility.py")

    async with client:
        tools = await client.list_tools()
        print("Client: Available tools:")
        if tools:
            for tool in tools:
                print(f"Client: {tool.name}")
        else:
            print("Client: None")

        resources = await client.list_resources()
        print("\nClient: Available resources:")
        if resources:
            for resource in resources:
                print(f"Client: {resource.uri}")
        else:
            print("Client: None")

        result = await client.call_tool(
            "get_status",
            {},
        )
        print("\nClient: get_status result:")
        print(f"Client: {result.data}")

        # result = await client.call_tool(
        #     "reset_system",
        #     {},
        # )


if __name__ == "__main__":
    asyncio.run(main())
