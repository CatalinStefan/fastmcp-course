from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context

mcp = FastMCP(name="Request Context Demo")


@mcp.tool
async def request_debug(ctx: Context = CurrentContext()) -> dict:

    info = {
        "request_id": ctx.request_id,
        "client_id": ctx.client_id,
    }

    try:
        info["session_id"] = ctx.session_id
    except RuntimeError:
        info["session_id"] = "session not established yet"

    # Client-provided metadata
    if ctx.request_context and ctx.request_context.meta:
        meta = ctx.request_context.meta
        info["meta"] = {
            "user_id": getattr(meta, "user_id", None),
            "trace_id": getattr(meta, "trace_id", None),
        }
    else:
        info["meta"] = None

    return info


if __name__ == "__main__":
    mcp.run()
