import httpx
import json
from typing import Any, Optional
import asyncio


class MCPClient:
    """Client for communicating with the MCP Server"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.client = httpx.AsyncClient()
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
    
    async def call_tool(self, tool_name: str, **kwargs) -> dict[str, Any]:
        """Call a tool on the MCP server"""
        try:
            response = await self.client.post(
                f"{self.base_url}/tools/{tool_name}",
                json=kwargs,
                timeout=30.0
            )
            return response.json()
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def extract_clauses(self, document_content: str, chunk_size: int = 800) -> dict[str, Any]:
        """Extract clauses from document"""
        return await self.call_tool(
            "extract_clauses",
            document_content=document_content,
            chunk_size=chunk_size
        )
    
    async def parse_document(self, content: str, source: str = "unknown") -> dict[str, Any]:
        """Parse a contract document"""
        return await self.call_tool(
            "parse_document",
            content=content,
            source=source
        )
    
    async def assess_risk(self, clause_content: str, contract_type: str = "general") -> dict[str, Any]:
        """Assess risk in a clause"""
        return await self.call_tool(
            "assess_risk",
            clause_content=clause_content,
            contract_type=contract_type
        )
    
    async def generate_embeddings(self, texts: list[str]) -> dict[str, Any]:
        """Generate embeddings for texts"""
        return await self.call_tool(
            "generate_embeddings",
            texts=texts
        )
    
    async def search_similar_clauses(self, query: str, top_k: int = 5) -> dict[str, Any]:
        """Search for similar clauses"""
        return await self.call_tool(
            "search_similar_clauses",
            query=query,
            top_k=top_k
        )


async def example_usage():
    """Example usage of MCP client"""
    client = MCPClient()
    try:
        result = await client.extract_clauses("Sample contract text here...")
        print(result)
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(example_usage())
