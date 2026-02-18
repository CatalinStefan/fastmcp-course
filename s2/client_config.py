import asyncio
from fastmcp import Client


config = {
    "mcpServers": {
        "math": {"command": "python", "args": ["./server_math.py"]},
        "text": {"command": "python", "args": ["./server_text.py"]},
    }
}


async def main():
    client = Client(config)

    async with client:
        sum_result = await client.call_tool(
            "math_add",
            {"a": 2, "b": 3},
        )
        print(sum_result.data)

        shout_result = await client.call_tool(
            "text_greet",
            {"text": "hello"},
        )
        print(shout_result.data)


if __name__ == "__main__":
    asyncio.run(main())
