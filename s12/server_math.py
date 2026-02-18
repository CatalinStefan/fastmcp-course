import sys
from fastmcp import FastMCP


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Math Server")


@mcp.tool
def square(x: int) -> int:
    log("Math Server: square called")
    return x * x


if __name__ == "__main__":
    mcp.run()
