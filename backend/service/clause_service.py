from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

class ClauseService:
    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100,
            separators=["\n\n", "\n", ";", "."]
        )

    def extract_clauses(self, documents: list[Document]) -> list[Document]:
        clauses = []

        for doc in documents:
            chunks = self.splitter.split_text(doc.page_content)
            for idx, chunk in enumerate(chunks):
                clauses.append(
                    Document(
                        page_content=chunk,
                        metadata={
                            "clause_id": idx,
                            "source": doc.metadata.get("source")
                        }
                    )
                )

        return clauses
