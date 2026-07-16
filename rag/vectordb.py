from langchain_chroma import Chroma

from app.settings import settings
from rag.embeddings import EmbeddingModel

class VectorDatabase:

    def __init__(self):
        embedding = EmbeddingModel()

        self.vector_db = Chroma(
            persist_directory="data/chroma",
            embedding_function=embedding.get_model()
        )

        def add_documents(self,documents):
            self.vector_db.add_documents(documents)

        def get_vectorstore(self):
            return self.vector_db