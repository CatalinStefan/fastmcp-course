from fastmcp import FastMCP

mcp = FastMCP("Versioning Demo Server")


@mcp.tool(version="1.0")
def calculate(x: int, y: int) -> int:
    return x + y


@mcp.tool(version="2.0")
def calculate(x: int, y: int, z: int = 1) -> int:
    return x + y + z


if __name__ == "__main__":
    mcp.run()
