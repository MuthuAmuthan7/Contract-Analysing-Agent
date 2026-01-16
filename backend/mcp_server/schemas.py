from pydantic import BaseModel, Field
from typing import Optional, List


class DocumentInput(BaseModel):
    """Input schema for document processing"""
    content: str = Field(..., description="Document content to process")
    source: Optional[str] = Field(None, description="Document source/filename")


class ClauseExtractionInput(BaseModel):
    """Input schema for clause extraction"""
    document_content: str = Field(..., description="Document text to extract clauses from")
    chunk_size: int = Field(default=800, description="Size of text chunks")


class RiskAssessmentInput(BaseModel):
    """Input schema for risk assessment"""
    clause_content: str = Field(..., description="Clause text to assess for risks")
    contract_type: Optional[str] = Field(None, description="Type of contract")


class EmbeddingInput(BaseModel):
    """Input schema for embedding generation"""
    texts: List[str] = Field(..., description="List of texts to embed")


class ToolResult(BaseModel):
    """Standard tool result schema"""
    success: bool = Field(..., description="Whether the operation succeeded")
    data: Optional[str] = Field(None, description="Result data")
    error: Optional[str] = Field(None, description="Error message if failed") 
