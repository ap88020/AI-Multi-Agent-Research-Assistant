from services.rag_service import RAGService


def main():

    rag = RAGService()

    while True:

        question = input("\nAsk: ")

        if question.lower() == "exit":
            break

        answer = rag.ask(question)

        print("\nAnswer:\n")
        print(answer)


if __name__ == "__main__":
    main()