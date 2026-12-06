
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("AR FASHIONS & GIFTS")


@mcp.tool()
def get_product_details(product_name: str) -> str:
    """Get product information for AR FASHIONS & GIFTS."""

    products = {
        "kumkum box": "Brass and handcrafted kumkum boxes are available. Contact the store for current price and availability.",
        "brass items": "Different brass gift and devotional items are available. Price depends on the product.",
        "return gifts": "Budget-friendly return gifts are available. Minimum order quantity depends on the product.",
        "jewellery box": "Decorative jewellery boxes are available. Contact the store for current price.",
        "thamboolam plates": "Thamboolam plates are available for traditional functions and gifting."
    }

    product_name = product_name.lower()

    for product, details in products.items():
        if product in product_name or product_name in product:
            return details

    return "Product information not found. Please contact AR FASHIONS & GIFTS for assistance."


@mcp.tool()
def get_shipping_policy() -> str:
    """Get shipping information."""

    return (
        "AR FASHIONS & GIFTS accepts shipping enquiries. "
        "Shipping charges depend on destination, package weight and dimensions. "
        "Please confirm the exact shipping charge with the store before payment."
    )


@mcp.tool()
def get_business_information() -> str:
    """Get AR FASHIONS & GIFTS business information."""

    return (
        "Business Name: AR FASHIONS & GIFTS\n"
        "Location: Vadapalani, Chennai, Tamil Nadu, India\n"
        "Website: https://www.arfashionsgifts.com\n"
        "Instagram: @ar_fashions_gifts\n"
        "Products: Return gifts, brass items, handcrafted items, "
        "women's accessories, devotional items and gift collections."
    )


if __name__ == "__main__":
    # Run MCP server using standard input/output
    mcp.run(transport="stdio")
