from pathlib import Path
from fastmcp import FastMCP
from fastmcp.server.providers import FileSystemProvider


provider = FileSystemProvider(Path(__file__).parent / "components")

mcp = FastMCP("Filesystem Provider Demo", providers=[provider])


@mcp.tool
def server_identity() -> str:
    return "filesystem_server"


if __name__ == "__main__":
    mcp.run()
