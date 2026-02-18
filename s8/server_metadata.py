import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class ToolMetadataInspector(Middleware):
    async def on_call_tool(self, context: MiddlewareContext, call_next):
        if context.fastmcp_context:
            try:
                tool = await context.fastmcp_context.fastmcp.get_tool(
                    context.message.name
                )

                if "slow" in tool.tags:
                    log(f"slow tool invoked: {tool.name}")

            except Exception:
                pass

        return await call_next(context)


mcp = FastMCP(name="Metadata Access Demo Server")

mcp.add_middleware(ToolMetadataInspector())


@mcp.tool(tags=["slow"])
async def generate_report() -> str:
    return "report generated"


@mcp.tool
async def ping() -> str:
    return "ping"


if __name__ == "__main__":
    mcp.run()
