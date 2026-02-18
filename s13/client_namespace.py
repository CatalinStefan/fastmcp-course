import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_namespace.py")

    async with client:
        tools = await client.list_tools()
        print("Client: Available tools:")
        for tool in tools:
            print(f"Client: {tool.name}")

        prompts = await client.list_prompts()
        print("\nClient: Available prompts:")
        for prompt in prompts:
            print(f"Client: {prompt.name}")

        resources = await client.list_resources()
        print("\nClient: Available resources:")
        for resource in resources:
            print(f"Client: {resource.uri}")

        tool_result = await client.call_tool(
            "api_status",
            {},
        )
        print("\nClient: Tool result:")
        print(f"Client: {tool_result}")

        prompt_result = await client.get_prompt(
            "api_welcome",
            {"name": "Alice"},
        )
        print("\nClient: Prompt result:")
        print(f"Client: {prompt_result}")

        resource_result = await client.read_resource(
            "data://api/info",
        )
        print("\nClient: Resource result:")
        print(f"Client: {resource_result}")


if __name__ == "__main__":
    asyncio.run(main())
