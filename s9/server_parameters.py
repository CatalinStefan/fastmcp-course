import sys
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context
from mcp.types import ModelPreferences, ModelHint


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP(name="Sampling Parameters Server")


@mcp.tool
async def sample_text(ctx: Context = CurrentContext()) -> str:
    reply = await ctx.sample(
        messages="Write one short sentence about FastMCP.",
        system_prompt="You are a technical documentation assistant.",
        temperature=0.2,
        max_tokens=1024,
        model_preferences=["claude-sonnet-4-20250514"],
        mask_error_details=True,
        # model_preferences=ModelPreferences(
        #     hints=[
        #         ModelHint(name="claude-sonnet-4-20250514"),
        #         ModelHint(name="claude-3-5-haiku-20241022"),
        #     ],
        #     intelligencePriority=0.8,
        #     speedPriority=0.3,
        #     costPriority=0.2,
        # ),
    )

    log(f"Text: {reply.text}")
    log(f"Result: {reply.result}")
    log(f"History: {reply.history}")

    return reply.text or ""


if __name__ == "__main__":
    mcp.run()
