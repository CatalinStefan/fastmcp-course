import sys
from fastmcp import FastMCP, Context
from fastmcp.server.sampling import SamplingTool
from fastmcp.dependencies import CurrentContext
from fastmcp.server.context import Context


def lookup_product(sku: str) -> str:
    """Look up a product by SKU and return its name and base price in USD."""
    catalog = {
        "SKU-100": {"name": "USB-C Charger 30W", "price_usd": 19.0},
        "SKU-200": {"name": "Wireless Mouse", "price_usd": 24.0},
    }
    item = catalog.get(sku)
    print(f"lookup_product called sku={sku!r}", file=sys.stderr, flush=True)
    if not item:
        return f"SKU not found: {sku}"
    return f"{item['name']} costs ${item['price_usd']:.2f} USD"


def shipping_quote(destination_country: str) -> str:
    """Return a simple flat shipping quote in USD for a destination country."""
    table = {
        "Spain": 8.0,
        "Singapore": 5.0,
        "United States": 7.0,
    }
    print(
        f"shipping_quote called destination_country={destination_country!r}",
        file=sys.stderr,
        flush=True,
    )
    price = table.get(destination_country, 12.0)
    return f"Shipping to {destination_country} is ${price:.2f} USD"


mcp = FastMCP(name="Sampling Tools Demo")

product_lookup = SamplingTool.from_function(
    lookup_product,
    name="product_lookup",
    description="Look up a product by SKU and return its name and base price in USD.",
)

quote_shipping = SamplingTool.from_function(
    shipping_quote,
    name="quote_shipping",
    description="Get a flat shipping quote in USD for a destination country.",
)


@mcp.tool
async def build_quote(
    sku: str, destination_country: str, ctx: Context = CurrentContext()
) -> str:
    print(
        f"build_quote start sku={sku!r} destination_country={destination_country!r}",
        file=sys.stderr,
        flush=True,
    )

    prompt = (
        "You are preparing a purchase quote.\n"
        "You must call both tools before answering.\n"
        "First, call lookup_product with the provided SKU.\n"
        "Then call quote_shipping with the provided destination country.\n"
        "After using both tools, produce a final quote with item, base price, shipping, and total.\n"
        f"SKU: {sku}\n"
        f"Destination: {destination_country}\n"
    )

    result = await ctx.sample(
        messages=prompt,
        tools=[product_lookup, quote_shipping],
    )

    print("build_quote done", file=sys.stderr, flush=True)
    return result.text or ""


if __name__ == "__main__":
    mcp.run()
