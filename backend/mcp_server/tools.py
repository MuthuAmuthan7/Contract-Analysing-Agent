from mcp_server import mcp
from typing import Any
from schemas import (
    DocumentInput,
    ClauseExtractionInput,
    RiskAssessmentInput,
    EmbeddingInput,
    ToolResult,
)
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from service.clause_service import ClauseService
from service.document_parser import DocumentService
from service.embeddings_service import EmbeddingService
from service.risk_service import RiskService
from langchain_core.documents import Document


@mcp.tool()
async def extract_clauses(
    document_content: str,
    chunk_size: int = 800,
) -> dict[str, Any]:
    """Extract and chunk contract clauses from document text"""
    try:
        clause_service = ClauseService()
        doc = Document(page_content=document_content)
        clauses = clause_service.extract_clauses([doc])
        return ToolResult(
            success=True,
            data=str([{"content": c.page_content, "id": c.metadata.get("clause_id")} for c in clauses])
        ).model_dump()
    except Exception as e:
        return ToolResult(
            success=False,
            error=str(e)
        ).model_dump()


@mcp.tool()
async def parse_document(
    content: str,
    source: str = "unknown",
) -> dict[str, Any]:
    """Parse contract document and extract metadata"""
    try:
        parser = DocumentService()
        result = parser.parse(content, source)
        return ToolResult(
            success=True,
            data=str(result)
        ).model_dump()
    except Exception as e:
        return ToolResult(
            success=False,
            error=str(e)
        ).model_dump()


@mcp.tool()
async def assess_risk(
    clause_content: str,
    contract_type: str = "general",
) -> dict[str, Any]:
    """Assess risk level and identify potential issues in contract clauses"""
    try:
        risk_service = RiskService()
        risks = risk_service.assess_clause(clause_content, contract_type)
        return ToolResult(
            success=True,
            data=str(risks)
        ).model_dump()
    except Exception as e:
        return ToolResult(
            success=False,
            error=str(e)
        ).model_dump()


@mcp.tool()
async def generate_embeddings(
    texts: list[str],
) -> dict[str, Any]:
    """Generate semantic embeddings for contract clauses"""
    try:
        embeddings_service = EmbeddingService()
        embeddings = embeddings_service.embed_texts(texts)
        return ToolResult(
            success=True,
            data=str(embeddings)
        ).model_dump()
    except Exception as e:
        return ToolResult(
            success=False,
            error=str(e)
        ).model_dump()


@mcp.tool()
async def search_similar_clauses(
    query: str,
    top_k: int = 5,
) -> dict[str, Any]:
    """Search for similar clauses using semantic similarity"""
    try:
        embeddings_service = EmbeddingService()
        results = embeddings_service.search_similar(query, top_k)
        return ToolResult(
            success=True,
            data=str(results)
        ).model_dump()
    except Exception as e:
        return ToolResult(
            success=False,
            error=str(e)
        ).model_dump()