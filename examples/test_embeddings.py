from rag.embeddings import EmbeddingModel

def main():

    embedding = EmbeddingModel()

    vector = embedding.embed_query(
        "What is Artificial Intellegence ?"
    )

    print("="*100)

    print(f"Vector Dimension : {len(vector)}")

    print()

    print("First 10 values")

    print(vector[:10])


if __name__ == "__main__":
    main()