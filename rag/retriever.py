from langchain_core.documents import Document

from rag.vectordb import VectorDatabase


class Retriever:

    def __init__(
        self,
        search_type: str = "similarity",
        k: int = 5,
    ) -> None:

        vector_db = VectorDatabase()

        self.retriever = vector_db.get_vectorstore().as_retriever(
            search_type=search_type,
            search_kwargs={
                "k": k,
            },
        )

    def retrieve(self, query: str) -> list[Document]:
        """
        Retrieve relevant chunks for a query.
        """

        return self.retriever.invoke(query)