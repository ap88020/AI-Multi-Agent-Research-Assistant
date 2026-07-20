from uuid import uuid4

from langchain_chroma import Chroma

from app.settings import settings
from rag.embeddings import EmbeddingModel


class VectorDatabase:
    """
    Handles all interactions with ChromaDB.
    """

    def __init__(self):
        embedding = EmbeddingModel()

        self.vector_db = Chroma(
            persist_directory=settings.VECTOR_DB_PATH,
            embedding_function=embedding.get_model(),
        )

    def add_documents(self, documents):
        """
        Add documents to Chroma with unique IDs.
        """

        ids = [str(uuid4()) for _ in documents]

        self.vector_db.add_documents(
            documents=documents,
            ids=ids,
        )

        print(f"✓ Added {len(documents)} chunks to ChromaDB.")

    def delete_all(self):
        """
        Delete all documents while keeping the same Chroma collection.
        """

        try:
            collection = self.vector_db._collection

            ids = collection.get()["ids"]

            if ids:
                self.vector_db.delete(ids=ids)
                print(f"✓ Deleted {len(ids)} existing chunks.")

            else:
                print("✓ Collection already empty.")

        except Exception as e:
            print(f"Error clearing vector database: {e}")

    def get_vectorstore(self):
        return self.vector_db

    def total_documents(self):
        """
        Return number of indexed chunks.
        """

        try:
            return self.vector_db._collection.count()
        except Exception:
            return 0