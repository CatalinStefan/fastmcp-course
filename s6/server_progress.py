import asyncio
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context

mcp = FastMCP(name="Progress Server")


@mcp.tool
async def count_to(limit: int, ctx: Context = CurrentContext()) -> str:
    """Count up to a number, reporting progress along the way."""

    for i in range(limit):
        await ctx.report_progress(progress=i, total=limit)
        await asyncio.sleep(0.3)

    await ctx.report_progress(progress=limit, total=limit)

    return f"Finished counting to {limit}"


if __name__ == "__main__":
    mcp.run()
