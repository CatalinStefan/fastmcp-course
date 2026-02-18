from fastmcp import FastMCP
from fastmcp.tools import Tool
from fastmcp.server.middleware.tool_injection import ToolInjectionMiddleware

mcp = FastMCP(name="Injection Demo Server")


def injected_add(a: int, b: int) -> int:
    return a + b


injected_tool = Tool.from_function(fn=injected_add, name="injected_add")

mcp.add_middleware(ToolInjectionMiddleware(tools=[injected_tool]))


@mcp.tool
async def normal_tool(x: int) -> int:
    return x * 2


if __name__ == "__main__":
    mcp.run()
