import asyncio
from fastmcp.client import Client


async def main():
    client = Client("./server_rate_limiting.py")

    async with client:
        for i in range(20):
            try:
                result = await client.call_tool("ping", {})
                print(f"Call {i}: success →", result.data)
            except Exception as e:
                print(f"Call {i}: blocked → {e}")

            await asyncio.sleep(0.2)


if __name__ == "__main__":
    asyncio.run(main())
