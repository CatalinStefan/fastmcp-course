import sys
from fastmcp import FastMCP
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context
import json

mcp = FastMCP(name="Resource & Prompt Demo")


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


@mcp.resource("resource://app_info")
def app_info():
    return json.dumps(
        {"name": "FastMCP App", "version": "1.0", "owner": "FastMCP developer"}
    )


@mcp.prompt
def describe_app(name: str, version: str):
    return f"""
You are describing an application.

Name: {name}
Version: {version}

Write a short, friendly description of this app.
""".strip()


@mcp.tool
async def summarize_app(ctx: Context = CurrentContext()) -> str:
    # Accessign resources
    resources = await ctx.list_resources()
    log(f"List resources: {resources}")

    result = await ctx.read_resource("resource://app_info")
    app_json = result.contents[0].content

    app = json.loads(app_json)

    # Accessing prompts
    prompts = await ctx.list_prompts()
    log(f"List prompts: {prompts}")

    prompt_result = await ctx.get_prompt(
        "describe_app",
        {
            "name": app["name"],
            "version": app["version"],
        },
    )

    return (
        "RESOURCE DATA:\n"
        f"{app}\n\n"
        "PROMPT CONTENT:\n"
        f"{prompt_result.messages[0].content}"
    )


if __name__ == "__main__":
    mcp.run()
