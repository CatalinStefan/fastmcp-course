import sys
from pathlib import Path
from fastmcp import FastMCP
from fastmcp.server.providers.skills import SkillsDirectoryProvider


def log(msg: str):
    print(msg, file=sys.stderr, flush=True)


mcp = FastMCP("Skills Demo Server")

mcp.add_provider(SkillsDirectoryProvider(roots=Path(__file__).parent / "skills"))


if __name__ == "__main__":
    mcp.run()
