import random
from fastmcp import FastMCP

mcp = FastMCP("Demo_Server")

@mcp.tool
def roll_dice(sides: int = 6) -> int:
    """Roll a dice with the specified number of sides."""
    return random.randint(1, sides)

@mcp.tool
def add_nums(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.resource("info: // server")
def get_server_info() -> dict:
    """Get server information."""
    return {
        "name": "Simple Calculator Server",
        "version": mcp.version,
        "tools": list(mcp.tools.keys()),
        "resources": list(mcp.resources.keys()),
    }
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)