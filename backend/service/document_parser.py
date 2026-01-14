from langchain_core.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_core.documents import Document
from pathlib import Path

class DocumentService:
    def load_contract(self, file_path: str) -> list[Document]:
        path = Path(file_path)

        if path.suffix == ".pdf":
            loader = PyPDFLoader(file_path)
        elif path.suffix in [".docx", ".doc"]:
            loader = Docx2txtLoader(file_path)
        else:
            raise ValueError("Unsupported file type")

        documents = loader.load()

        return documents
