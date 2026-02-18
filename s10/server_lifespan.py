import sys
from fastmcp import FastMCP
from fastmcp.server.context import Context
from fastmcp.server.lifespan import lifespan


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


@lifespan
async def app_lifespan(server):
    log("Server starting up")
    try:
        yield {"state": {"counter": 0}}
    finally:
        log("Server shutting down")


mcp = FastMCP(
    name="Lifespan Demo Server",
    lifespan=app_lifespan,
)


@mcp.tool
async def get_server_state(ctx: Context) -> str:
    state = ctx.lifespan_context["state"]
    state["counter"] += 1
    return f"Tool calls since startup: {state['counter']}"


@mcp.tool
async def shutdown_server() -> str:
    log("Shutdown requested by client")
    sys.exit(0)


if __name__ == "__main__":
    mcp.run()
