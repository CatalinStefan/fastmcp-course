import sys
from fastmcp import FastMCP
from server_math import mcp as math_server


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Main Server")

log("Registering LocalProvider tools")


@mcp.tool
def add(a: int, b: int) -> int:
    log("Main Server LocalProvider: add called")
    return a + b


log("Mounting Math Server as provider")
mcp.mount(math_server)


if __name__ == "__main__":
    mcp.run()
