import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class DefaultArgumentInjector(Middleware):
    async def on_call_tool(self, context: MiddlewareContext, call_next):
        if context.message.name == "multiply":
            args = context.message.arguments
            if "b" not in args:
                args["b"] = 1
                log("injected default b=1")

        return await call_next(context)


mcp = FastMCP(name="Request Modification Demo Server")

mcp.add_middleware(DefaultArgumentInjector())


@mcp.tool
async def multiply(a: int, b: int) -> int:
    return a * b


if __name__ == "__main__":
    mcp.run()
