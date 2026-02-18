import asyncio
from fastmcp.client import Client


async def progress_handler(progress: float, total: float | None, message: str | None):
    if total is not None:
        percent = (progress / total) * 100
        print(f"Progress: {percent:.0f}%")
    else:
        print(f"Progress: {progress}")


async def main():
    client = Client(
        "./server_progress.py",
        progress_handler=progress_handler,
    )

    async with client:
        result = await client.call_tool(
            "count_to",
            {"limit": 11},
        )
        print("Result:", result)


if __name__ == "__main__":
    asyncio.run(main())
