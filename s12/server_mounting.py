from fastmcp import FastMCP
from server_mounting_math import math

main = FastMCP("Main Server")

main.mount(math, namespace="math")


@main.tool
def echo(text: str) -> str:
    return text


if __name__ == "__main__":
    main.run()
