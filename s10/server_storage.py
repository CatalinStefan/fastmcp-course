import sys
import time
from fastmcp import FastMCP
from fastmcp.server.middleware.caching import ResponseCachingMiddleware
from key_value.aio.stores.disk import DiskStore


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Storage Backend Demo")

mcp.add_middleware(
    ResponseCachingMiddleware(cache_storage=DiskStore(directory="cache"))
)


@mcp.tool
def expensive_operation(x: int) -> str:
    log("Computing expensive operation")
    time.sleep(3)
    return f"Result for {x}"


if __name__ == "__main__":
    mcp.run()
