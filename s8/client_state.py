import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_state.py")

    async with client:
        print((await client.call_tool("record_event", {})).data)
        print((await client.call_tool("record_event", {})).data)
        print((await client.call_tool("record_event", {})).data)
        print((await client.call_tool("get_summary", {})).data)


if __name__ == "__main__":
    asyncio.run(main())
