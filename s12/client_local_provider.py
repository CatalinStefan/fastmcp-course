import asyncio
from fastmcp import Client


async def call_server(arg: str):
    config = {
        "mcpServers": {
            "srv": {
                "command": "python",
                "args": ["./server_local_provider.py", arg],
            }
        }
    }

    async with Client(config) as client:
        identify = await client.call_tool("identify", {})
        name = await client.call_tool("server_name", {})
        print(f"Client: identify={identify.data}")
        print(f"Client: name={name.data}")
        print("")


async def main():
    await call_server("one")
    await call_server("two")


if __name__ == "__main__":
    asyncio.run(main())
