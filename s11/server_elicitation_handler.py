from dataclasses import dataclass
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context


mcp = FastMCP("Elicitation Demo Server")


@dataclass
class UserProfile:
    name: str
    age: int


@mcp.tool
async def collect_profile(
    ctx: Context = CurrentContext(),
) -> str:
    result = await ctx.elicit(
        message="Please enter your profile information",
        response_type=UserProfile,
    )

    if result.action == "accept":
        user = result.data
        return f"User {user.name}, age {user.age}"
    elif result.action == "decline":
        return "User declined to provide information"
    else:
        return "Operation cancelled"


if __name__ == "__main__":
    mcp.run()
