from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context
from mcp.types import (
    ToolListChangedNotification,
    ResourceListChangedNotification,
    PromptListChangedNotification,
)

mcp = FastMCP(name="Notification Demo Server")


@mcp.tool
async def trigger_manual_notifications(
    ctx: Context = CurrentContext(),
) -> str:
    await ctx.send_notification(ToolListChangedNotification())
    await ctx.send_notification(ResourceListChangedNotification())
    await ctx.send_notification(PromptListChangedNotification())
    return "Manual notifications sent"


if __name__ == "__main__":
    mcp.run()
