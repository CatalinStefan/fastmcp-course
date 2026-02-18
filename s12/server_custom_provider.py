from collections.abc import Sequence, Callable
from fastmcp import FastMCP
from fastmcp.server.providers import Provider
from fastmcp.tools import Tool


class DictToolProvider(Provider):
    def __init__(self, tools: dict[str, Callable]):
        super().__init__()
        self._tools = [Tool.from_function(fn, name=name) for name, fn in tools.items()]

    async def _list_tools(self) -> Sequence[Tool]:
        return self._tools


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


mcp = FastMCP(
    "Custom Provider Demo",
    providers=[
        DictToolProvider(
            {
                "add": add,
                "multiply": multiply,
            }
        )
    ],
)


if __name__ == "__main__":
    mcp.run()
