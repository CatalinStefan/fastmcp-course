import asyncio
from fastmcp import FastMCP
from fastmcp.server.middleware.error_handling import ErrorHandlingMiddleware
from fastmcp.server.middleware.timing import TimingMiddleware
from fastmcp.server.middleware.logging import LoggingMiddleware

mcp = FastMCP(name="Combined Middleware Demo Server")

mcp.add_middleware(ErrorHandlingMiddleware(transform_errors=True))

mcp.add_middleware(TimingMiddleware())

mcp.add_middleware(LoggingMiddleware(include_payloads=False))


@mcp.tool
async def slow_divide(a: int, b: int) -> float:
    await asyncio.sleep(1)
    return a / b


if __name__ == "__main__":
    mcp.run()
