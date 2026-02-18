import sys
import asyncio
from fastmcp import FastMCP
from fastmcp.dependencies import Progress
from fastmcp.server.tasks import TaskConfig
from datetime import timedelta


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP(name="Background Task Demo")


@mcp.tool(task=TaskConfig(mode="optional", poll_interval=timedelta(seconds=2)))
async def slow_counter(
    steps: int,
    progress: Progress = Progress(),
) -> str:
    log(f"Starting background task with {steps} steps \n")

    await progress.set_total(steps)

    for i in range(steps):
        await asyncio.sleep(1)
        await progress.set_message(f"Step {i + 1} of {steps}")
        await progress.increment()

    log("Background task completed")
    return f"Counted to {steps}"


if __name__ == "__main__":
    mcp.run()
