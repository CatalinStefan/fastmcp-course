import sys
from fastmcp import FastMCP
from fastmcp.server.transforms import ResourcesAsTools


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Resources As Tools Demo")


@mcp.resource("config://app")
def app_config() -> str:
    log("app_config resource read")
    return "version=1.0"


@mcp.resource("user://{user_id}/profile")
def user_profile(user_id: str) -> str:
    log(f"user_profile resource read for {user_id}")
    return f"profile for user {user_id}"


mcp.add_transform(ResourcesAsTools(mcp))


if __name__ == "__main__":
    mcp.run()
