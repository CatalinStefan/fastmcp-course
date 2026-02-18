import asyncio
from fastmcp import Client


async def message_handler(message):
    """Handle MCP notifications from the server."""
    if hasattr(message, "root"):
        method = message.root.method

        if method == "notifications/tools/list_changed":
            print("[NOTIFICATION] Tools have changed")

        elif method == "notifications/resources/list_changed":
            print("[NOTIFICATION] Resources have changed")

        elif method == "notifications/prompts/list_changed":
            print("[NOTIFICATION] Prompts have changed")

        else:
            # Uncomment if you want to see *all* messages
            # print("[MESSAGE]", message)
            pass


async def main():
    client = Client(
        "./server_notifications.py",
        message_handler=message_handler,
    )

    async with client:
        await client.call_tool("trigger_manual_notifications", {})


if __name__ == "__main__":
    asyncio.run(main())
