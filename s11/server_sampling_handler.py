from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context


mcp = FastMCP("Sampling Demo Server")


@mcp.tool
async def rewrite_text(text: str, ctx: Context = CurrentContext()) -> str:
    result = await ctx.sample(
        # messages=f"Rewrite the following text in a funny humorous tone, use lots of emojis:\n{text}",
        messages=f"Rewrite the following text in corporate speak, that talks a lot but says nothing useful:\n{text}",
        system_prompt="You are a helpful and highly creative writing assistant.",
        temperature=0.8,
        max_tokens=120,
        model_preferences=["claude-sonnet-4-20250514"],
    )
    return result.text or ""


if __name__ == "__main__":
    mcp.run()
