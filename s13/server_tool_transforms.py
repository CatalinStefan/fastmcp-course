import sys
from fastmcp import FastMCP
from fastmcp.server.transforms import ToolTransform
from fastmcp.tools.tool_transform import ToolTransformConfig


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Tool Transform Demo")


@mcp.tool
def internal_lookup(term: str) -> str:
    log(f"internal_lookup called with {term}")
    return f"found results for {term}"


mcp.add_transform(
    ToolTransform(
        {
            "internal_lookup": ToolTransformConfig(
                name="search",
                description="Search for information by keyword.",
            )
        }
    )
)


if __name__ == "__main__":
    mcp.run()
