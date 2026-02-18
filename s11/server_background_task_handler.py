import asyncio
from fastmcp import FastMCP
from fastmcp.dependencies import Progress


mcp = FastMCP("Background Task Demo")


@mcp.tool(task=True)
async def slow_computation(
    duration: int,
    progress: Progress = Progress(),
) -> str:
    await progress.set_total(duration)

    for i in range(duration):
        await asyncio.sleep(1)
        await progress.set_message(f"step {i + 1} of {duration}")
        await progress.increment()

    return f"Completed in {duration} seconds"


if __name__ == "__main__":
    mcp.run()
