import asyncio
import logging
from fastmcp.client import Client
from fastmcp.client.logging import LogMessage


logging.basicConfig(
    level=logging.DEBUG,
    format="%(name)s %(levelname)s: %(message)s",
)

LEVEL_MAP = logging.getLevelNamesMapping()


async def log_handler(message: LogMessage):
    logger_name = message.logger or "mcp.server"
    logger = logging.getLogger(logger_name)

    msg = message.data.get("msg")
    extra = message.data.get("extra")

    level = LEVEL_MAP.get(message.level.upper(), logging.INFO)
    logger.log(level, msg, extra=extra)


async def main():
    client = Client(
        "./server_logging_handler.py",
        log_handler=log_handler,
    )

    async with client:
        print("\n --------------- item 1")
        result = await client.call_tool("process_item", {"item_id": 1})
        print(f"Client: {result}")
        print("\n --------------- item 0")
        await client.call_tool("process_item", {"item_id": 0})
        print("\n --------------- item -1")
        await client.call_tool("process_item", {"item_id": -1})


if __name__ == "__main__":
    asyncio.run(main())
