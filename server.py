from mcp.server import MCPServer
mcp = MCPServer("FirstMCP")


@mcp.tool()
def add(x: int, y: int) -> int:
    """Adds two numbers together."""
    return x + y


@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    return f"Hello, {name}!"


@mcp.prompt()
def greet_user(name: str, style: str = "friendly") -> str:
    """Generates a greeting for the user."""
    if style == "friendly":
        return f"Hey {name}! How's it going?"
    elif style == "formal":
        return f"Good day, {name}. I hope you are well."
    else:
        return f"Hello, {name}!"
