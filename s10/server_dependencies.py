import sys
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext, CurrentFastMCP, Depends
from fastmcp.server.context import Context


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


def get_config() -> dict:
    log("Resolving config dependency")
    return {
        "environment": "development",
        "version": "1.0",
    }


mcp = FastMCP(name="Dependency Injection Demo")


@mcp.tool
async def describe_environment(
    query: str,
    ctx: Context = CurrentContext(),
    server: FastMCP = CurrentFastMCP(),
    config: dict = Depends(get_config),
) -> str:
    await ctx.info(f"Handling query: {query}")

    result = (
        f"Query: {query}\n"
        f"Server name: {server.name}\n"
        f"Environment: {config['environment']}\n"
        f"Version: {config['version']}"
    )

    log("Tool executed with injected dependencies")
    return result


if __name__ == "__main__":
    mcp.run()
