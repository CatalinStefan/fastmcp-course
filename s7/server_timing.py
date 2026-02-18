import asyncio
from fastmcp import FastMCP
from fastmcp.server.middleware.timing import TimingMiddleware

mcp = FastMCP(name="Timing Demo Server")

mcp.add_middleware(TimingMiddleware())


@mcp.tool
async def slow_multiply(a: int, b: int) -> int:
    await asyncio.sleep(1.5)
    return a * b


if __name__ == "__main__":
    mcp.run()
