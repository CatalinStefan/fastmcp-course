import asyncio
import json
from fastmcp import Client


async def main():
    client = Client("./server_converting_prompts.py")

    async with client:
        tools = await client.list_tools()
        print("Client: Available tools:")
        for tool in tools:
            print(f"Client: {tool.name}")

        list_result = await client.call_tool(
            "list_prompts",
            {},
        )
        print("\nClient: list_prompts result:")
        print(f"Client: {list_result.data}")

        prompt_result = await client.call_tool(
            "get_prompt",
            {
                "name": "summarize",
                "arguments": {
                    "text": "FastMCP transforms modify components as they flow."
                },
            },
        )
        print("\nClient: get_prompt result:")
        print(f"Client: {prompt_result.data}")

        parsed = json.loads(prompt_result.data)
        print("\nClient: Rendered message content:")
        print(f"Client: {parsed["messages"][0]["content"]}")


if __name__ == "__main__":
    asyncio.run(main())
