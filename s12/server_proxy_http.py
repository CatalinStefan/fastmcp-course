import sys
from fastmcp import FastMCP


mcp = FastMCP("HTTP Backend")


@mcp.tool
def quote_of_the_day() -> str:
    return "measure twice, cut once"


if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000)
