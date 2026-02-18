import sys
from dotenv import load_dotenv
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context
from fastmcp.client.sampling.handlers.openai import OpenAISamplingHandler

load_dotenv()


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP(
    name="Fallback Handler Server",
    sampling_handler=OpenAISamplingHandler(
        default_model="gpt-4o-mini",
    ),
    sampling_handler_behavior="fallback",
)


@mcp.tool
async def explain_fallback(
    ctx: Context = CurrentContext(),
) -> str:
    log("Server is requesting LLM sampling")

    result = await ctx.sample("Why si the sky blue? - short paragraph please")

    log("Model reply:")
    log(result.text or "")

    return result.text or ""


if __name__ == "__main__":
    mcp.run()
