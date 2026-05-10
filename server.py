from mcp.server.fastmcp import FastMCP

# ── 1. Create the server ──────────────────────────────────────────────
mcp = FastMCP("hello-world")


# ── 2. TOOL — model can call this like a function ─────────────────────
@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to someone by name."""
    return f"Hello, {name}! This came from your MCP server."


@mcp.tool()
def add_numbers(a: int, b: int) -> str:
    """Add two numbers together."""
    result = a + b
    return f"{a} + {b} = {result}"


# ── 3. RESOURCE — model can read this like a file ─────────────────────
@mcp.resource("info://server")
def server_info() -> str:
    """Static info about this server."""
    return """
    Name: Hello World MCP Server
    Version: 1.0.0
    Purpose: Learning MCP fundamentals
    Tools: say_hello, add_numbers
    """


# ── 4. PROMPT — reusable prompt template ──────────────────────────────
@mcp.prompt()
def greeting_prompt(name: str) -> str:
    """A prompt template for greeting someone."""
    return f"Please greet {name} warmly and ask them what they'd like help with today."


# ── 5. Run ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    mcp.run()   # stdio transport by default