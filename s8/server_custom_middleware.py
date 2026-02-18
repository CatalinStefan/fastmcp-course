import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class SimpleToolLogger(Middleware):
    async def on_call_tool(self, context: MiddlewareContext, call_next):
        log(f"Starting tool: {context.message.name}")
        result = await call_next(context)
        log(f"Finished tool: {context.message.name}")
        return result


mcp = FastMCP(name="Custom Middleware Demo Server")

mcp.add_middleware(SimpleToolLogger())


@mcp.tool
async def square(x: int) -> int:
    log(f"Tool execution with parameter x={x}")
    return x * x


if __name__ == "__main__":
    mcp.run()
