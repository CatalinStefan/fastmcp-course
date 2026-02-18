import sys
from fastmcp import FastMCP
from fastmcp.server.transforms import PromptsAsTools


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Prompts As Tools Demo")


@mcp.prompt
def summarize(text: str) -> str:
    log("summarize prompt rendered")
    return f"Summarize the following text:\n{text}"


@mcp.prompt
def greet(name: str) -> str:
    log("greet prompt rendered")
    return f"Say hello to {name}"


mcp.add_transform(PromptsAsTools(mcp))


if __name__ == "__main__":
    mcp.run()
