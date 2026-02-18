import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class HookDemoMiddleware(Middleware):
    async def on_message(self, context: MiddlewareContext, call_next):
        log(f"on_message fired {context.method}")
        return await call_next(context)

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        log("on_call_tool fired")
        return await call_next(context)


mcp = FastMCP(name="Hooks Demo Server")

mcp.add_middleware(HookDemoMiddleware())


@mcp.tool
async def greet(name: str) -> str:
    return f"Hello, {name}"


if __name__ == "__main__":
    mcp.run()
