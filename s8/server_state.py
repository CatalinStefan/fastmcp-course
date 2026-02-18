import sys
from fastmcp import FastMCP, Context
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class SessionLabelMiddleware(Middleware):
    def __init__(self, label: str):
        self.label = label

    async def on_initialize(self, context: MiddlewareContext, call_next):
        if context.fastmcp_context:
            await context.fastmcp_context.set_state("label", self.label)
            log(f"stored session label: {self.label}")

        await call_next(context)


mcp = FastMCP(name="State Demo Server")

mcp.add_middleware(SessionLabelMiddleware(label="demo-session"))


@mcp.tool
async def record_event(ctx: Context) -> int:
    count = await ctx.get_state("events") or 0
    await ctx.set_state("events", count + 1)
    return count + 1


@mcp.tool
async def get_summary(ctx: Context) -> str:
    label = await ctx.get_state("label")
    count = await ctx.get_state("events") or 0
    return f"{label}: {count} events"


if __name__ == "__main__":
    mcp.run()
