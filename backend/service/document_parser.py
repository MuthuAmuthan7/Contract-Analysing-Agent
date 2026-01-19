from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_core.documents import Document
from pathlib import Path

class DocumentService:
    def __init__(self , file_path : str) : 
        self.file_path = file_path
    def load_contract(self) -> list[Document]:
        path = Path(self.file_path)
        if path.suffix == ".pdf":
            loader = PyPDFLoader(self.file_path)
        elif path.suffix in [".docx", ".doc"]:
            loader = Docx2txtLoader(self.file_path)
        else:
            raise ValueError("Unsupported file type")

        documents = loader.load()

        return documents
    
