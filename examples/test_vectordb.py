from rag.loaders import DocumentLoader
from rag.splitter import DocumentSplitter
from rag.vectordb import VectorDatabase


def main():

    documents = DocumentLoader.load(
        "data/raw/AI.pdf"
    )

    splitter = DocumentSplitter()

    chunks = splitter.split(documents)

    vectordb = VectorDatabase()

    vectordb.add_documents(chunks)

    collection = vectordb.get_vectorstore()._collection

    print(f"Total vectors in Chroma: {collection.count()}")

    print("=" * 60)
    print("Documents stored successfully!")
    print(f"Chunks Stored: {len(chunks)}")


if __name__ == "__main__":
    main()