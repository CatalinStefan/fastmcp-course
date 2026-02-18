import asyncio
from fastmcp import Client


async def main():
    client = Client("http://127.0.0.1:8000/mcp")

    async with client:
        print("Client connected")
        await client.call_tool("hello", {})
        await asyncio.sleep(5)

        print("Client exiting")


if __name__ == "__main__":
    asyncio.run(main())
