import sys
from fastmcp import FastMCP
from fastmcp.server.transforms import Namespace


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Namespace Demo")
mcp.add_transform(Namespace("api"))


@mcp.tool
def status() -> str:
    log("status tool called")
    return "ok"


@mcp.prompt
def welcome(name: str) -> str:
    log("welcome prompt called")
    return f"Welcome, {name}"


@mcp.resource("data://info")
def info() -> str:
    log("info resource accessed")
    return "service information"


if __name__ == "__main__":
    mcp.run()
