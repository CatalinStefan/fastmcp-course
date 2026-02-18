from fastmcp import FastMCP
from fastmcp.server.context import Context
from fastmcp.dependencies import CurrentContext
from fastmcp.server.elicitation import (
    AcceptedElicitation,
    DeclinedElicitation,
    CancelledElicitation,
)

mcp = FastMCP(name="Reminder Server (Defaults)")


@mcp.tool
async def create_reminder(ctx: Context = CurrentContext()) -> str:
    # Turn 1: reminder text
    result = await ctx.elicit(
        "What should the reminder say?",
        response_type=str,
    )

    match result:
        case AcceptedElicitation(data=text):
            await ctx.info(f"Reminder text: {text}")
        case DeclinedElicitation():
            text = "Don't fall asleep at work"
            await ctx.info("No text provided, using default")
        case CancelledElicitation():
            return "Reminder creation cancelled."

    # Turn 2: reminder delay
    result = await ctx.elicit(
        "In how many minutes should I remind you?",
        response_type=int,
    )

    match result:
        case AcceptedElicitation(data=minutes):
            await ctx.info(f"Reminder delay: {minutes} minutes")
        case DeclinedElicitation():
            minutes = 5
            await ctx.info("No time provided, using default (5 minutes)")
        case CancelledElicitation():
            return "Reminder creation cancelled."

    # Turn 3: confirmation (ENUM, not free text)
    result = await ctx.elicit(
        f"Create reminder '{text}' in {minutes} minutes?",
        response_type=["yes", "no"],
    )

    match result:
        # Anything except explicit "no" proceeds
        case AcceptedElicitation(data="yes"):
            await ctx.info("Reminder confirmed")
            return f"Reminder set: '{text}' in {minutes} minutes"

        case AcceptedElicitation(data="no"):
            return "Reminder creation declined by user."

        case DeclinedElicitation():
            await ctx.info("No confirmation provided, assuming yes")
            return f"Reminder set: '{text}' in {minutes} minutes"

        case CancelledElicitation():
            return "Reminder creation cancelled."


if __name__ == "__main__":
    mcp.run()
