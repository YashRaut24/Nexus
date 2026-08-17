# Nexus/mcp_server/server.py
# New
from fastmcp import FastMCP
from .tools import web_search, calculate, read_file

# Initialize FastMCP server named "Nexus"
mcp = FastMCP("Nexus")

@mcp.tool()
def web_search_tool(query: str) -> str:
    """Search the web for current or real-time information."""
    return web_search(query)

@mcp.tool()
def calculator_tool(expression: str) -> str:
    """Evaluate basic mathematical expressions cleanly and safely."""
    return calculate(expression)

@mcp.tool()
def read_file_tool(file_path: str) -> str:
    """Read content from a local file in the workspace."""
    return read_file(file_path)

if __name__ == "__main__":
    # Runs the MCP server via stdio transport protocol
    mcp.run()