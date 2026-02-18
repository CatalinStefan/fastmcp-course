import asyncio
from fastmcp import Client
from fastmcp.client.elicitation import ElicitResult


async def elicitation_handler(message, response_type, params, context):
    print(f"\n[SERVER ASKS] {message}")
    print("Press Enter to decline, type 'cancel' to abort")

    user_input = input("> ").strip()

    if user_input.lower() == "cancel":
        return ElicitResult(action="cancel")

    if user_input == "":
        return ElicitResult(action="decline")

    if response_type is None:
        return ElicitResult(action="accept")

    return response_type(value=user_input)


async def main():
    client = Client(
        "./server_elicitation.py",  # your existing server
        elicitation_handler=elicitation_handler,
    )

    async with client:
        result = await client.call_tool("create_reminder", {})
        print(f"\n[FINAL RESULT] {result}")


if __name__ == "__main__":
    asyncio.run(main())
