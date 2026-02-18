import sys
from fastmcp import FastMCP
from fastmcp.server import create_proxy


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Proxy Server")


@mcp.tool
def proxy_status() -> str:
    log("proxy server proxy_status called")
    return "proxy is running"


# backend = create_proxy("http://127.0.0.1:8000/mcp", name="backend")
# mcp.mount(backend)


config = {
    "mcpServers": {
        "backend": {
            "url": "http://127.0.0.1:8000/mcp",
            "transport": "http",
        }
    }
}

proxy = create_proxy(config)
mcp.mount(proxy)


if __name__ == "__main__":
    mcp.run()
