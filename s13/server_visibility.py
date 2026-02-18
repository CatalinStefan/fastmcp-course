import sys
from fastmcp import FastMCP


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Visibility Demo")


@mcp.tool(tags={"public"})
def get_status() -> str:
    log("get_status called")
    return "ok"


@mcp.tool(tags={"admin"})
def reset_system() -> str:
    log("reset_system called")
    return "system reset"


@mcp.resource("data://info")
def info() -> str:
    log("info resource accessed")
    return "internal service info"


mcp.disable(tags={"admin"})
mcp.disable(components={"resource"})


if __name__ == "__main__":
    log("VISIBILITY KEYS VERSION LOADED")
    mcp.run()
