import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_request.py")

    async with client:
        result = await client.call_tool(
            "request_debug",
            {},
            meta={
                "user_id": "user-42",
                "trace_id": "trace-abc-999",
            },
        )

        print(result.data)

        result = await client.call_tool("request_debug")
        print(result.data)
        result = await client.call_tool("request_debug")
        print(result.data)
        result = await client.call_tool("request_debug")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
