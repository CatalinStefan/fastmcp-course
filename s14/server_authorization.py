import sys
from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import StaticTokenVerifier
from fastmcp.server.auth import require_scopes, restrict_tag
from fastmcp.server.middleware import AuthMiddleware


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


auth = StaticTokenVerifier(
    tokens={
        "dev-user-token": {"client_id": "user", "scopes": ["read"]},
        "dev-admin-token": {"client_id": "admin", "scopes": ["read", "write", "admin"]},
    }
)

mcp = FastMCP(
    "Authorization Demo",
    auth=auth,
    middleware=[AuthMiddleware(auth=restrict_tag("admin", scopes=["admin"]))],
)


@mcp.tool
def read_data() -> str:
    log("Read data")
    return "Public data"


@mcp.tool(auth=require_scopes("write"))
def write_data() -> str:
    log("Write data")
    return "Data written"


@mcp.tool(tags={"admin"})
def delete_data() -> str:
    log("Delete data")
    return "All data deleted"


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
    )
