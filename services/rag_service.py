from langchain_core.output_parsers import StrOutputParser

from llm.mistral import get_llm
from prompts.rag_prompt import rag_prompt
from rag.retriever import Retriever
from services.schemas import RagResponse, Source


class RAGService:
    def __init__(self):
        self.retriever = Retriever()
        self.llm = get_llm()
        self.parser = StrOutputParser()

    def ask(self, question: str) -> RagResponse:

        documents = self.retriever.retrieve(question)

        if not documents:
            return RagResponse(
                answer="I couldn't find any relevant information in the uploaded document.",
                sources=[],
            )

        context = "\n\n".join(
            doc.page_content
            for doc in documents
        )

        chain = (
            rag_prompt
            | self.llm
            | self.parser
        )

        answer = chain.invoke(
            {
                "context": context,
                "question": question,
            }
        )

        sources = []
        seen = set()

        for doc in documents:

            metadata = doc.metadata

            key = (
                metadata.get("source"),
                metadata.get("page"),
            )

            if key in seen:
                continue

            seen.add(key)

            sources.append(
                Source(
                    file_name=metadata.get("source", "Unknown"),
                    page=metadata.get("page", 0),
                )
            )

        return RagResponse(
            answer=answer,
            sources=sources,
        )