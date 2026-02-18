import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_caching.py")

    async with client:
        print("First call (should be slow):")
        result1 = await client.call_tool("slow_add", {"a": 2, "b": 3})
        print("Result:", result1.data)

        print("\nSecond call (should be fast, cached):")
        result2 = await client.call_tool("slow_add", {"a": 2, "b": 3})
        print("Result:", result2.data)

        await asyncio.sleep(5)

        print("\nThird call (slow, cache expired):")
        result3 = await client.call_tool("slow_add", {"a": 2, "b": 3})
        print("Result:", result3.data)


if __name__ == "__main__":
    asyncio.run(main())
