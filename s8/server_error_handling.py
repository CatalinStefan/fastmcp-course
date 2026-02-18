import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.exceptions import ToolError


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class ErrorLoggingMiddleware(Middleware):
    async def on_request(self, context: MiddlewareContext, call_next):
        try:
            return await call_next(context)
        except Exception as e:
            log(f"error in {context.method}: {type(e).__name__}: {e}")
            raise


mcp = FastMCP(name="Error Handling Demo Server")

mcp.add_middleware(ErrorLoggingMiddleware())


@mcp.tool
async def divide(a: int, b: int) -> float:
    if b == 0:
        raise ToolError("division by zero")
    return a / b


if __name__ == "__main__":
    mcp.run()
