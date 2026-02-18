from fastmcp import FastMCP

mcp = FastMCP(
    name="Pagination Demo Server",
    list_page_size=3,
)


@mcp.tool
def tool_a() -> str:
    return "A"


@mcp.tool
def tool_b() -> str:
    return "B"


@mcp.tool
def tool_c() -> str:
    return "C"


@mcp.tool
def tool_d() -> str:
    return "D"


@mcp.tool
def tool_e() -> str:
    return "E"


@mcp.tool
def tool_f() -> str:
    return "F"


@mcp.tool
def tool_g() -> str:
    return "G"


if __name__ == "__main__":
    mcp.run()
