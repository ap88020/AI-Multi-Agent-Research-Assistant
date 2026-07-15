from app.logger import logger
from llm.chat import  chat

from llm.parser import parser
from rag.loaders import DocumentLoader

print(parser.get_format_instructions())

def main():
    documents = DocumentLoader.load(
        "data/raw/AI.pdf"
    )

    print(f"Loaded {len(documents)} documents\n")

    first_docs = documents[0]

    print("=" * 50)
    print("CONTENT\n")
    print(first_docs.page_content[:500])

    print("\n")

    print("=" * 50)
    print("METADATA\n")
    print(first_docs.metadata)



if __name__ == "__main__":
    main()