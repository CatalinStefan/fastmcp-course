import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.exceptions import ToolError


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class EnvironmentGate(Middleware):
    def __init__(self, environment: str, restricted_tools: set[str]):
        self.environment = environment
        self.restricted_tools = restricted_tools

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        tool_name = context.message.name

        if self.environment == "prod" and tool_name in self.restricted_tools:
            log(f"blocked {tool_name} in prod")
            raise ToolError(f"{tool_name} is not available in production")

        log(f"allowed {tool_name} in {self.environment}")
        return await call_next(context)


mcp = FastMCP(name="Constructor Demo Server")

mcp.add_middleware(
    EnvironmentGate(
        environment="prod",
        restricted_tools={"reset_database"},
    )
)


@mcp.tool
async def reset_database() -> str:
    return "database reset"


@mcp.tool
async def status() -> str:
    return "ok"


if __name__ == "__main__":
    mcp.run()
