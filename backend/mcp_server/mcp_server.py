from typing import Any
from mcp.server.fastmcp import FastMCP
import json

# Initialize MCP server
mcp = FastMCP(
    name="Contract Analysis MCP Server",
    description="MCP server for intelligent contract analysis, risk assessment, and clause extraction"
)


# Import tools after MCP initialization
from tools import (
    extract_clauses,
    parse_document,
    assess_risk,
    generate_embeddings,
    search_similar_clauses,
)


async def main():
    """Run the MCP server"""
    async with mcp.run() as server:
        print(f"MCP Server running: {server}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())