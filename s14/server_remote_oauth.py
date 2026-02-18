import os
import sys
from fastmcp import FastMCP
from fastmcp.server.auth.providers.workos import AuthKitProvider
from dotenv import load_dotenv

load_dotenv()


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


auth = AuthKitProvider(
    authkit_domain=os.environ["AUTHKIT_DOMAIN"],
    base_url=os.environ["BASE_URL"],
)

mcp = FastMCP("Remote OAuth Demo", auth=auth)


@mcp.tool
def whoami() -> str:
    log("whoami called")
    return "Authenticated request"


if __name__ == "__main__":
    log("Starting server")
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
    )
