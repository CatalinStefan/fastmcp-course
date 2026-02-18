import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_versioning.py")

    async with client:
        default = await client.call_tool(
            "calculate",
            {"x": 1, "y": 2},
        )
        print("Default version result:")
        print(default.data)

        v1 = await client.call_tool(
            "calculate",
            {"x": 1, "y": 2},
            version="1.0",
        )
        print("\nVersion 1.0 result:")
        print(v1.data)

        v2 = await client.call_tool(
            "calculate",
            {"x": 1, "y": 2, "z": 3},
            version="2.0",
        )
        print("\nVersion 2.0 result:")
        print(v2.data)


if __name__ == "__main__":
    asyncio.run(main())
