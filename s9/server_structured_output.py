import sys
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context
from pydantic import BaseModel


def log(msg: str):
    print(f"{msg} \n", file=sys.stderr, flush=True)


mcp = FastMCP(name="Structured Output Server")


class SummaryResult(BaseModel):
    title: str
    summary: str
    key_points: list[str]


@mcp.tool
async def summarize_topic(
    topic: str,
    ctx: Context = CurrentContext(),
) -> SummaryResult:
    log(f"Summarizing topic: {topic}")

    result = await ctx.sample(
        messages=f"Write a sentence about {topic}.",
        result_type=SummaryResult,
    )

    log(result)

    log("Raw text returned by model:")
    log(result.text)

    log("Validated object:")
    log(str(result.result))

    return result.result


if __name__ == "__main__":
    mcp.run()
