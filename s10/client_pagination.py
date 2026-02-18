import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_pagination.py")

    async with client:
        page = await client.list_tools_mcp()
        page_number = 1

        while True:
            print(f"Page {page_number}: {[tool.name for tool in page.tools]}")

            if page.nextCursor is None:
                break

            page = await client.list_tools_mcp(cursor=page.nextCursor)
            page_number += 1


if __name__ == "__main__":
    asyncio.run(main())
