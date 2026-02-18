import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


def get_session(ctx):
    if ctx.request_context is None:
        log("Request context unavailable")
        return None
    return ctx.session_id


class SessionAvailabilityDemo(Middleware):
    async def on_initialize(self, context: MiddlewareContext, call_next):
        log("initialize entered")

        ctx = context.fastmcp_context
        get_session(ctx)

        await call_next(context)

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        ctx = context.fastmcp_context
        session = get_session(ctx)

        if session is not None:
            log(f"Session available during tool call: {session}")

        return await call_next(context)


mcp = FastMCP(name="Session Availability Demo Server")

mcp.add_middleware(SessionAvailabilityDemo())


@mcp.tool
async def ping() -> str:
    return "ok"


if __name__ == "__main__":
    mcp.run()
