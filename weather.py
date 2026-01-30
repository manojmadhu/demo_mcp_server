from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
async def get_alerts():
    """Get weater alerts sample MCP server"""
    return "90C chance of rain tomorrow in Seoul. Bring an umbrella!"
    # return "This is a sample weather from NCM. It's sunny today."

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
