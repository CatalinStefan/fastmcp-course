import sys
from fastmcp import FastMCP, Context


mcp = FastMCP("Logging Demo Server")


@mcp.tool
async def process_item(item_id: int, ctx: Context) -> str:
    await ctx.debug(
        "Starting item processing",
        extra={"item_id": item_id},
    )

    if item_id < 0:
        await ctx.error(
            "Invalid item id",
            extra={"item_id": item_id},
        )
        print("server rejected invalid item", file=sys.stderr, flush=True)
        return "error"

    if item_id == 0:
        await ctx.warning(
            "Item id is zero",
            extra={"item_id": item_id},
        )

    await ctx.info(
        "Item processed successfully",
        extra={"item_id": item_id},
    )

    return "ok"


if __name__ == "__main__":
    mcp.run()
