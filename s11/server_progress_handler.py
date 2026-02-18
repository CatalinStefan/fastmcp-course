import asyncio
from fastmcp import FastMCP, Context
from fastmcp.dependencies import CurrentContext


mcp = FastMCP("Progress Demo Server")


@mcp.tool
async def process_items(items: list[str], ctx: Context = CurrentContext()) -> dict:
    total = len(items)
    results = []

    for i, item in enumerate(items):
        await ctx.report_progress(
            progress=i,
            total=total,
            message=f"processing {item}",
        )
        await asyncio.sleep(0.2)
        results.append(item.upper())

    await ctx.report_progress(
        progress=total,
        total=total,
        message="processing complete",
    )

    return {
        "processed": len(results),
        "results": results,
    }


if __name__ == "__main__":
    mcp.run()
