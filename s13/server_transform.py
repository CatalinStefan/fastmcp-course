import sys
from collections.abc import Sequence
from fastmcp import FastMCP
from fastmcp.server.transforms import Transform, GetToolNext
from fastmcp.tools.tool import Tool


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class UppercaseToolNames(Transform):
    async def list_tools(self, tools: Sequence[Tool]) -> Sequence[Tool]:
        return [t.model_copy(update={"name": t.name.upper()}) for t in tools]

    async def get_tool(
        self, name: str, call_next: GetToolNext, **kwargs
    ) -> Tool | None:
        original_name = name.lower()
        tool = await call_next(original_name, **kwargs)
        if tool is None:
            return None
        return tool.model_copy(update={"name": name})


mcp = FastMCP("Transform Demo")
mcp.add_transform(UppercaseToolNames())


@mcp.tool
def echo(message: str) -> str:
    log(f"echo called with: {message}")
    return message


if __name__ == "__main__":
    mcp.run()
