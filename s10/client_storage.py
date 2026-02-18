import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_storage.py")

    async with client:
        result1 = await client.call_tool(
            "expensive_operation",
            {"x": 10},
        )
        print("First call:")
        print(result1.data)

        result2 = await client.call_tool(
            "expensive_operation",
            {"x": 10},
        )
        print("\nSecond call:")
        print(result2.data)


if __name__ == "__main__":
    asyncio.run(main())
