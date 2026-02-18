import sys
from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.resources import Resource
from fastmcp.prompts import Prompt


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


class OperationHookDemo(Middleware):
    async def on_initialize(self, context: MiddlewareContext, call_next):
        log("on_initialize")
        await call_next(context)

    async def on_list_tools(self, context: MiddlewareContext, call_next):
        log("on_list_tools")
        return await call_next(context)

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        log(
            f"on_call_tool: name={context.message.name} arguments={context.message.arguments}"
        )
        return await call_next(context)

    async def on_list_resources(self, context: MiddlewareContext, call_next):
        log("on_list_resources")
        return await call_next(context)

    async def on_read_resource(self, context: MiddlewareContext, call_next):
        log(f"on_read_resource: uri={context.message.uri}")
        return await call_next(context)

    async def on_list_prompts(self, context: MiddlewareContext, call_next):
        log("on_list_prompts")
        return await call_next(context)

    async def on_get_prompt(self, context: MiddlewareContext, call_next):
        log(
            f"on_get_prompt: name={context.message.name} arguments={context.message.arguments}"
        )
        return await call_next(context)


class RawHandlerDemo(Middleware):
    async def __call__(self, context: MiddlewareContext, call_next):
        log(f"raw enter: {context.method}")
        result = await call_next(context)
        log(f"raw exit: {context.method}")
        return result


mcp = FastMCP(name="Operation Hooks Demo Server")

mcp.add_middleware(OperationHookDemo())
# mcp.add_middleware(RawHandlerDemo())


@mcp.tool
async def add(a: int, b: int) -> int:
    return a + b


@mcp.resource("demo://data")
async def demo_resource() -> str:
    return "resource content"


@mcp.prompt(name="demo_prompt")
def demo_prompt():
    return "demo prompt"


if __name__ == "__main__":
    mcp.run()
