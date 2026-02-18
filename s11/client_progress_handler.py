import asyncio
from fastmcp.client import Client


async def progress_handler(
    progress: float,
    total: float | None,
    message: str | None,
) -> None:
    if total is not None:
        percent = (progress / total) * 100
        print(f"CLIENT PROGRESS {percent:.0f}% {message}")
    else:
        print(f"CLIENT PROGRESS {progress} {message}")


async def per_call_progress_handler(
    progress: float,
    total: float | None,
    message: str | None,
) -> None:
    print(f"OVERRIDE {progress}/{total} {message}")


async def main():
    client = Client(
        "./server_progress_handler.py",
        progress_handler=progress_handler,
    )

    async with client:
        await client.call_tool(
            "process_items",
            {"items": ["alpha", "beta", "gamma"]},
        )

        await client.call_tool(
            "process_items",
            {"items": ["one", "two"]},
            progress_handler=per_call_progress_handler,
        )


if __name__ == "__main__":
    asyncio.run(main())
