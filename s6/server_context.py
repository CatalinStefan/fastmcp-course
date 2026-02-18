from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context

mcp = FastMCP(name="Greeting Server")


@mcp.tool
async def greet(name: str, ctx: Context = CurrentContext()) -> str:
    await ctx.info(f"Greeting requested for user: {name}")
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
