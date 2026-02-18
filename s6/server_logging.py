from fastmcp import FastMCP
from fastmcp.server.context import Context
from fastmcp.dependencies import CurrentContext

mcp = FastMCP(name="Logging Demo Server")


@mcp.tool
async def compute_sum(numbers: list[int], ctx: Context = CurrentContext()) -> int:
    await ctx.debug("compute_sum called")
    await ctx.info(f"Received {len(numbers)} numbers")

    total = 0
    for i, n in enumerate(numbers):
        await ctx.debug(f"Adding number", extra={"index": i, "value": n})
        total += n

    await ctx.info("Computation complete", extra={"result": total})

    return total


if __name__ == "__main__":
    mcp.run()
