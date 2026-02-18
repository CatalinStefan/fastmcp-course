import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.exceptions import ToolError


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class AdminToolFilter(Middleware):
    def __init__(self, role: str):
        self.role = role

    async def on_list_tools(self, context: MiddlewareContext, call_next):
        tools = await call_next(context)

        if self.role != "admin":
            filtered = [t for t in tools if "admin" not in t.tags]
            log("filtered admin tools from list")
            return filtered

        return tools

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        if context.fastmcp_context:
            tool = await context.fastmcp_context.fastmcp.get_tool(context.message.name)

            if self.role != "admin" and "admin" in tool.tags:
                log(f"blocked direct call to {tool.name}")
                raise ToolError("Tool not found")

        return await call_next(context)


mcp = FastMCP(name="Filtering Demo Server")

mcp.add_middleware(AdminToolFilter(role="user"))


@mcp.tool(tags=["admin"])
async def delete_all() -> str:
    return "all data deleted"


@mcp.tool
async def status() -> str:
    return "ok"


if __name__ == "__main__":
    mcp.run()
