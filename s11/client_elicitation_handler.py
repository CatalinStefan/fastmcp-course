import asyncio
from fastmcp.client import Client
from fastmcp.client.elicitation import (
    ElicitResult,
    ElicitRequestParams,
    RequestContext,
)


async def elicitation_handler(
    message: str,
    response_type: type | None,
    params: ElicitRequestParams,
    context: RequestContext,
):
    print("CLIENT ELICITATION REQUEST")
    print("Message:", message)
    print("Response type:", response_type)
    print("Requested schema:", params.requestedSchema)
    print("Request id:", context.request_id)

    if response_type is None:
        return ElicitResult(action="accept")

    values = {}
    for field in response_type.__dataclass_fields__:
        raw = input(f"{field}: ")
        if not raw:
            return ElicitResult(action="decline")
        values[field] = int(raw) if field == "age" else raw

    return ElicitResult(
        action="accept",
        content=response_type(**values),
    )


async def main():
    client = Client(
        "./server_elicitation_handler.py",
        elicitation_handler=elicitation_handler,
    )

    async with client:
        result = await client.call_tool("collect_profile", {})
        print("CLIENT RECEIVED RESULT:")
        print(result.data)


if __name__ == "__main__":
    asyncio.run(main())
