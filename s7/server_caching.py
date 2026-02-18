import asyncio
import sys
from fastmcp import FastMCP
from fastmcp.server.middleware.caching import (
    ResponseCachingMiddleware,
    CallToolSettings,
)


mcp = FastMCP(name="Caching Demo Server")


mcp.add_middleware(
    ResponseCachingMiddleware(
        call_tool_settings=CallToolSettings(
            ttl=5,
            included_tools={"slow_add"},
        )
    )
)


@mcp.tool
async def slow_add(a: int, b: int) -> int:
    print("slow_add: simulating expensive computation...", file=sys.stderr, flush=True)
    await asyncio.sleep(2)
    return a + b


if __name__ == "__main__":
    mcp.run()
