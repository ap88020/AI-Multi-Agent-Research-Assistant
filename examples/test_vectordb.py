from rag.loaders import DocumentLoader
from rag.splitter import DocumentSplitter
from rag.vectordb import VectorDatabase


def main():

    documents = DocumentLoader.load(
        "data/raw/AI.pdf"
    )

    # Development Mode
    documents = documents[:10]

    splitter = DocumentSplitter()

    chunks = splitter.split(documents)

    vectordb = VectorDatabase()

    vectordb.add_documents(chunks)

    print("=" * 60)

    print("Documents stored successfully!")

    print()

    print(f"Chunks Stored : {len(chunks)}")


if __name__ == "__main__":
    main()