import sys
from fastmcp import FastMCP
from fastmcp.server.providers import LocalProvider


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


shared = LocalProvider()


@shared.tool
def identify() -> str:
    return "hello from shared provider"


def make_server_one():
    mcp = FastMCP("Server One", providers=[shared])

    @mcp.tool
    def server_name() -> str:
        log("server_one handling request")
        return "server_one"

    return mcp


def make_server_two():
    mcp = FastMCP("Server Two", providers=[shared])

    @mcp.tool
    def server_name() -> str:
        log("server_two handling request")
        return "server_two"

    return mcp


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise RuntimeError("expected server name")

    if sys.argv[1] == "one":
        make_server_one().run()
    elif sys.argv[1] == "two":
        make_server_two().run()
    else:
        raise RuntimeError("unknown server")
