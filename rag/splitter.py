from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

class DocumentSplitter:
    """
    Split documents into smaller chunks for embedding and retrieval.
    """
    def __init__(self,chunk_size: int = 1000, chunk_overlap : int = 200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                " ",
                ""
            ],
        )

    def split(self, documents: list[Document]) -> list[Document]:
        return self.text_splitter.split_documents(documents)