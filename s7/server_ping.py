from fastmcp import FastMCP
from fastmcp.server.middleware import PingMiddleware


mcp = FastMCP("Ping Demo Server")

mcp.add_middleware(PingMiddleware(interval_ms=500))


@mcp.tool
def hello() -> str:
    return "hello"


if __name__ == "__main__":
    mcp.run(transport="http", port=8000)
