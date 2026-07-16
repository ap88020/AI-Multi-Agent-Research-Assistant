from rag.loaders import DocumentLoader
from rag.splitter import DocumentSplitter


def main() -> None:
    print("=" * 80)
    print("AI Multi-Agent Research Assistant")
    print("=" * 80)

    # Load PDF
    documents = DocumentLoader.load("data/raw/AI.pdf")

    print(f"\n✅ Total Documents Loaded : {len(documents)}")

    # Show first few pages
    print("\n" + "=" * 80)
    print("FIRST 3 DOCUMENTS")
    print("=" * 80)

    for i, doc in enumerate(documents[:3]):
        print(f"\n📄 Document {i + 1}")
        print("-" * 80)

        content = doc.page_content.strip()

        if content:
            print(content[:500])
        else:
            print("⚠️ No text found on this page.")

        print("\nMetadata:")
        print(doc.metadata)

    # Split documents
    splitter = DocumentSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = splitter.split(documents)

    print("\n" + "=" * 80)
    print("CHUNK INFORMATION")
    print("=" * 80)

    print(f"\n✅ Total Chunks Created : {len(chunks)}")

    # Display first 3 chunks
    for i, chunk in enumerate(chunks[:3]):
        print(f"\n🧩 Chunk {i + 1}")
        print("-" * 80)

        content = chunk.page_content.strip()

        if content:
            print(content[:500])
        else:
            print("⚠️ Empty Chunk")

        print("\nMetadata:")
        print(chunk.metadata)


if __name__ == "__main__":
    main()