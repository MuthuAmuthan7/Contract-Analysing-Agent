from typing import List, Dict, Any, Optional
from uuid import uuid4
import os

from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

import cohere
from dotenv import load_dotenv
import logging 

load_dotenv()


class EmbeddingService:
    """
    Embeds text using Cohere's embed-english-v4.0 model
    and stores results in Qdrant with metadata.
    """

    def __init__(
        self,
        collection_name: Optional[str] = None,
        qdrant_url: Optional[str] = None,
        api_key: Optional[str] = None,
        vector_size: int = 1536,  # Cohere embed-v4 = 1536 dims
        cohere_key: Optional[str] = None,
        model_name: str = "embed-v4.0"
    ):

        # ----------------------------------------
        # Resolve environment variables
        # ----------------------------------------
        self.collection_name = collection_name or os.getenv("QDRANT_COLLECTION_NAME")
        self.qdrant_url = qdrant_url or os.getenv("QDRANT_URL")
        self.api_key = api_key or os.getenv("QDRANT_API_KEY")
        self.cohere_key = cohere_key or os.getenv("COHERE_API_KEY")

        if not self.collection_name:
            raise ValueError("QDRANT_COLLECTION_NAME is missing.")

        if not self.qdrant_url:
            raise ValueError("QDRANT_URL is missing.")

        if not self.cohere_key:
            raise ValueError("COHERE_API_KEY is missing.")

        # ----------------------------------------
        # Initialize Cohere client
        # ----------------------------------------
        self.model_name = model_name
        self.vector_size = vector_size
        self.cohere = cohere.ClientV2(api_key=self.cohere_key)

        # ----------------------------------------
        # Initialize Qdrant
        # ----------------------------------------
        self.client = QdrantClient(
            url=self.qdrant_url,
            api_key=self.api_key,
        )

        self._ensure_collection()

        # LangChain wrapper (embedding functions will NOT be used here)
        # self.vector_store = QdrantVectorStore(
        #     client=self.client,
        #     collection_name=self.collection_name,
        #     embedding=None,  # We manually compute embeddings
        # )

    # ------------------------------------------------------------------
    # Ensure collection exists
    # ------------------------------------------------------------------
    def _ensure_collection(self):
        existing = [c.name for c in self.client.get_collections().collections]

        if self.collection_name not in existing:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=self.vector_size,         # MUST match Cohere dims
                    distance=Distance.COSINE
                )
            )

    # ------------------------------------------------------------------
    # Cohere embedding helpers
    # ------------------------------------------------------------------
    def embed_text(self, text: str) -> List[float]:
        response = self.cohere.embed(
            model=self.model_name,
            texts=[text],
            input_type="search_document"
        )
        return response.embeddings.float[0]

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        response = self.cohere.embed(
            model=self.model_name,
            texts=texts,
            input_type="search_document"
        )
        return response.embeddings.float 

    # ------------------------------------------------------------------
    # Store text → Qdrant
    # ------------------------------------------------------------------
    def store_documents(
        self,
        texts: List[str],
        metadatas: List[Dict[str, Any]],
    ) -> List[str]:

        if not texts:
            raise ValueError("No texts provided.")

        if len(texts) != len(metadatas):
            raise ValueError("Texts and metadata length mismatch.")

        # Compute embeddings using Cohere
        vectors = self.embed_texts(texts)

        ids = [str(uuid4()) for _ in texts]

        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                {
                    "id": ids[i],
                    "vector": vectors[i],
                    "payload": metadatas[i],
                }
                for i in range(len(texts))
            ]
        )

        return ids


if __name__ == "__main__" : 
    service = EmbeddingService()

    logging.info("Testing Qdrant ") 

    texts = [
        "The agreement shall automatically renew for one year.",
        "The vendor is not liable for indirect damages."
    ]

    metadatas = [
        {"clause_id": 1, "type": "renewal"},
        {"clause_id": 2, "type": "liability"}
    ]

    ids = service.store_documents(texts, metadatas)

    print("Stored IDs:", ids)
    print("Qdrant test OK!")
