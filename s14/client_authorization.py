import asyncio
from fastmcp import Client


async def run_user_client():
    client = Client(
        "http://127.0.0.1:8000/mcp",
        auth="dev-user-token",
    )

    async with client:
        print("Client: read_data ->", (await client.call_tool("read_data", {})).data)
        try:
            await client.call_tool("write_data", {})
        except Exception:
            print("Client: write_data denied")
        try:
            await client.call_tool("delete_data", {})
        except Exception:
            print("Client: delete_data denied")


async def run_admin_client():
    client = Client(
        "http://127.0.0.1:8000/mcp",
        auth="dev-admin-token",
    )

    async with client:
        print("Client: read_data ->", (await client.call_tool("read_data", {})).data)
        print("Client: write_data ->", (await client.call_tool("write_data", {})).data)
        print(
            "Client: delete_data ->", (await client.call_tool("delete_data", {})).data
        )


async def main():
    await run_user_client()
    print("------------------------")
    await run_admin_client()


if __name__ == "__main__":
    asyncio.run(main())
