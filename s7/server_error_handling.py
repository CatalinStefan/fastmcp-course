from fastmcp import FastMCP
from fastmcp.server.middleware.error_handling import ErrorHandlingMiddleware

mcp = FastMCP(name="Error Handling Demo Server")

mcp.add_middleware(
    ErrorHandlingMiddleware(transform_errors=True, include_traceback=False)
)


@mcp.tool
async def divide(a: int, b: int) -> float:
    return a / b


if __name__ == "__main__":
    mcp.run()
