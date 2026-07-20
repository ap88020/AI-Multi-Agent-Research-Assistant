from rag.loaders import DocumentLoader
from rag.splitter import DocumentSplitter
from rag.vectordb import VectorDatabase


class DocumentProcessor:
    """
    End-to-end document processing pipeline.

    PDF
      ↓
    Load
      ↓
    Split
      ↓
    Embed
      ↓
    Store in Chroma
    """

    def __init__(self):

        self.splitter = DocumentSplitter()
        self.vector_db = VectorDatabase()

    def process(self, pdf_path: str):

        print("=" * 60)
        print("Loading document...")

        documents = DocumentLoader.load(pdf_path)

        print(f"Loaded {len(documents)} pages")

        print("=" * 60)
        print("Splitting document...")

        chunks = self.splitter.split(documents)

        print(f"Created {len(chunks)} chunks")

        print("=" * 60)
        print("Creating embeddings...")

        self.vector_db.delete_all()

        self.vector_db.add_documents(chunks)

        print("=" * 60)
        print("Document Indexed Successfully!")

        print(f"Total Chunks: {len(chunks)}")

        return len(chunks)