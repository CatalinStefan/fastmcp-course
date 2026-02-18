import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_transform.py")

    async with client:
        tools = await client.list_tools()
        print("Client: Available tools:")
        for tool in tools:
            print(f"Client: {tool.name}")

        result = await client.call_tool(
            "ECHO",
            {"message": "hello"},
        )
        print("\nClient: Tool result:")
        print(f"Client: {result.data}")


if __name__ == "__main__":
    asyncio.run(main())
