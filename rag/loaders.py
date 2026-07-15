from pathlib import Path
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
)

from langchain_core.documents import Document


class DocumentLoader:

    @staticmethod
    def load_pdf(file_path: str) -> list[Document]:
        loader = PyPDFLoader(file_path)
        return loader.load()
    
    @staticmethod
    def load_text(file_path: str) -> list[Document]:
        loader = TextLoader(file_path,encoding="utf-8")
        return loader.load()
    
    @staticmethod
    def load_docs(file_path: str) -> list[Document]:
        loader = Docx2txtLoader(file_path)
        return loader.load()
    
    @staticmethod
    def load(file_path: str) -> list[Document]:
        path = Path(file_path)

        suffix = path.suffix.lower()

        if suffix == ".pdf":
            return DocumentLoader.load_pdf(file_path)
        elif suffix == ".text":
            return DocumentLoader.load_text(file_path)
        elif suffix == ".docs":
            return DocumentLoader.load_docs(file_path)
        
        raise ValueError(
            f"Unsupported file format : {suffix}"
        )
            