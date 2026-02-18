import asyncio
from fastmcp import Client


async def main():
    async with Client("./server_proxy.py") as client:
        status = await client.call_tool("proxy_status", {})
        print(status.data)

        quote = await client.call_tool("quote_of_the_day", {})
        print(quote.data)


if __name__ == "__main__":
    asyncio.run(main())
