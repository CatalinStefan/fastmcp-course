import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class ResultAnnotator(Middleware):
    async def on_call_tool(self, context: MiddlewareContext, call_next):
        result = await call_next(context)

        if context.message.name == "compute":
            result.structured_content["source"] = "server"
            log("response annotated")

        return result


mcp = FastMCP(name="Response Modification Demo Server")

mcp.add_middleware(ResultAnnotator())


@mcp.tool
async def compute(x: int) -> int:
    return x * 2


if __name__ == "__main__":
    mcp.run()
