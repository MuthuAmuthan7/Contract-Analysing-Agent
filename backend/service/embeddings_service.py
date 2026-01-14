from typing import List, Dict, Any
from uuid import uuid4

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from dotenv import load_dotenv

load_dotenv()


class EmbeddingService:
    def __init__(
        self,
        model_name: str,
        qdrant_url: str,
        collection_name: str,
        api_key: str | None = None,
    ):
        """
        model_name      : sentence-transformers model name
        qdrant_url      : Qdrant endpoint
        collection_name : Qdrant collection
        api_key         : Optional (Qdrant Cloud)
        """

        self.embeddings = HuggingFaceEmbeddings(
            model_name=model_name
        )

        self.client = QdrantClient(
            url=qdrant_url,
            api_key=api_key,
        )

        self.vector_store = QdrantVectorStore(
            client=self.client,
            collection_name=collection_name,
            embedding=self.embeddings,
        )

    # -----------------------------
    # Store text → embeddings
    # -----------------------------

    def store_documents(
        self,
        texts: List[str],
        metadatas: List[Dict[str, Any]],
    ) -> List[str]:

        if len(texts) != len(metadatas):
            raise ValueError("Texts and metadata length mismatch")

        documents = [
            Document(
                page_content=texts[i],
                metadata=metadatas[i],
            )
            for i in range(len(texts))
        ]

        ids = [str(uuid4()) for _ in documents]

        self.vector_store.add_documents(
            documents=documents,
            ids=ids,
        )

        return ids
    
if __name__ == "__main__" : 
    EmbeddingService()
