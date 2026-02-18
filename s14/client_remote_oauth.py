import asyncio
from fastmcp import Client


async def main():
    try:
        async with Client("http://127.0.0.1:8000/mcp"):
            pass
    except Exception:
        print("Client rejected: OAuth authentication required")


if __name__ == "__main__":
    asyncio.run(main())
