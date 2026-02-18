import sys
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP(name="Sampling Demo Server")


@mcp.tool
async def sample_text(ctx: Context = CurrentContext()) -> str:
    reply = await ctx.sample("Write one short sentence about FastMCP.")

    log(f"Result: {reply}\n")
    log(f"Text: {reply.text}\n")
    log(f"Result: {reply.result}\n")
    log(f"History {reply.history}\n")

    return reply.text


if __name__ == "__main__":
    mcp.run()
