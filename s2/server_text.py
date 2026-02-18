import sys
from fastmcp import FastMCP


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Text Server")


@mcp.tool
def greet(text: str) -> str:
    log(f"greet called with {text}")
    return text.upper()


if __name__ == "__main__":
    mcp.run()
