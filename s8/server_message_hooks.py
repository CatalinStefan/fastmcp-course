import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class MessageHookDemo(Middleware):
    async def on_message(self, context: MiddlewareContext, call_next):
        log(f"on_message: {context.method}")
        return await call_next(context)

    async def on_request(self, context: MiddlewareContext, call_next):
        log(f"on_request: {context.method}")
        return await call_next(context)

    async def on_notification(self, context: MiddlewareContext, call_next):
        log(f"on_notification: {context.method}")
        await call_next(context)


mcp = FastMCP(name="Message Hooks Demo Server")

mcp.add_middleware(MessageHookDemo())


@mcp.tool
async def echo(text: str) -> str:
    return text


if __name__ == "__main__":
    mcp.run()
