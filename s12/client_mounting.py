import asyncio
from fastmcp import Client


async def main():
    async with Client("./server_mounting.py") as client:
        tools = await client.list_tools()

        print(f"{len(tools)} tools available: \n")

        for tool in tools:
            print(f"{tool}\n")

        result = await client.call_tool(
            "math_add",
            {"a": 2, "b": 3},
        )
        print(f"math_add result: {result.data}")

        result = await client.call_tool(
            "math_multiply",
            {"a": 4, "b": 5},
        )
        print(f"math_multiply result: {result.data}")

        result = await client.call_tool(
            "echo",
            {"text": "hello"},
        )
        print(f"echo result: {result.data}")


if __name__ == "__main__":
    asyncio.run(main())
