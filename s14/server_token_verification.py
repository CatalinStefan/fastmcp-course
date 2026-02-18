import sys
from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


auth = StaticTokenVerifier(tokens={"dev-token-123": {"client_id": "client-123"}})

mcp = FastMCP("Token Verification", auth=auth)


@mcp.tool
def protected_tool() -> str:
    log("Protected tool executed")
    return "Access granted"


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
    )
