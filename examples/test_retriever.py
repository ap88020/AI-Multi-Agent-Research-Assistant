from rag.retriever import Retriever


def main():

    retriever = Retriever()

    docs = retriever.retrieve("What is machine learning?")

    print(f"Retrieved: {len(docs)} documents")

    for i, doc in enumerate(docs, 1):
        print(f"\nDocument {i}")
        print("Metadata:", doc.metadata)
        print(doc.page_content[:300])


if __name__ == "__main__":
    main()