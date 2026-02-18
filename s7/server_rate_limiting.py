from fastmcp import FastMCP
from fastmcp.server.middleware.rate_limiting import RateLimitingMiddleware
import sys


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP(name="Rate Limiting Demo Server")

mcp.add_middleware(
    RateLimitingMiddleware(max_requests_per_second=1.0, burst_capacity=5)
)


@mcp.tool
async def ping() -> str:
    log("ping executed")
    return "pong"


if __name__ == "__main__":
    mcp.run()
