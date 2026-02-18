import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_injection.py")

    async with client:
        result1 = await client.call_tool("normal_tool", {"x": 3})
        print("normal_tool result:", result1.data)

        result2 = await client.call_tool("injected_add", {"a": 2, "b": 5})
        print("injected_add result:", result2.data)


if __name__ == "__main__":
    asyncio.run(main())
