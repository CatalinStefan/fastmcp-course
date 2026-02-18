from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context

mcp = FastMCP(name="FastMCP Server")


@mcp.tool
async def generate_report(ctx: Context = CurrentContext()) -> str:
    server_name = ctx.fastmcp.name
    transport = ctx.transport
    # transport = "streamable-http"

    # Simulate different behavior depending on transport
    if transport == "stdio":
        report = "Summary: System OK."
    elif transport in ("sse", "streamable-http"):
        report = (
            "Detailed Report:\n"
            "- CPU: Normal\n"
            "- Memory: Normal\n"
            "- Disk: Normal\n"
            "- Network: Normal\n"
        )
    else:
        report = "Unknown transport; minimal output."

    return f"Server: {server_name}\n" f"Transport: {transport}\n\n" f"{report}"


if __name__ == "__main__":
    mcp.run()
