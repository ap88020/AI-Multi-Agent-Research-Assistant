from rag.loaders import DocumentLoader
from rag.splitter import DocumentSplitter
from rag.embeddings import EmbeddingModel


def main():

    documents = DocumentLoader.load(
        "data/raw/AI.pdf"
    )

    splitter = DocumentSplitter()

    chunks = splitter.split(documents)

    embedding = EmbeddingModel()

    texts = [
        chunk.page_content
        for chunk in chunks[:5]
    ]

    vectors = embedding.embed_documents(
        texts
    )

    print(f"Chunks : {len(texts)}")

    print()

    print(f"Embeddings : {len(vectors)}")

    print()

    print(f"Embedding Dimension : {len(vectors[0])}")


if __name__ == "__main__":
    main()