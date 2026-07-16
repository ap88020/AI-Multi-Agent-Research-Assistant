from langchain_huggingface import HuggingFaceEmbeddings

from app.settings import settings

class EmbeddingModel:
    def __init__(self) -> None:
        self.embedding_model = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )
   
    def embed_query(self, query: str) -> list[float]:
        return self.embedding_model.embed_query(query)
    
    def embed_documents(self,documents:list[str]) -> list[list[float]]:
        return self.embedding_model.embed_documents(documents)
    
    def get_model(self):
        return self.embedding_model
    
