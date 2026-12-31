from services.document_service import (
    initialize_documents
)

from retrieval.retriever_service import (
    get_retriever
)

from chains.rag_chain import (
    build_rag_chain
)


def main():

    print("=" * 55)
    print("ENTERPRISE MULTI-DOCUMENT RAG APPLICATION")
    print("=" * 55)

    # Load documents and create vector database
    vectorstore = initialize_documents()

    # Create retriever
    print("\nSTEP 4: Creating retriever...")

    retriever = get_retriever(
        vectorstore
    )

    print("Retriever created successfully.")

    # Create RAG chain
    print("\nSTEP 5: Initializing Groq LLM...")

    rag_chain = build_rag_chain(
        retriever
    )

    print("Groq LLM initialized successfully.")

    print("\nRAG APPLICATION READY")
    print("Ask questions about your company documents.")
    print("Type exit to stop the application.")

    while True:

        question = input(
            "\nEnter your question: "
        ).strip()

        if question.lower() in ["exit", "quit"]:

            print(
                "\nThank you for using the RAG application."
            )

            break

        if not question:

            print("Please enter a valid question.")

            continue

        try:

            print("\nSearching relevant documents...")

            answer = rag_chain.invoke(
                question
            )

            print("\nAI ANSWER")
            print("-" * 55)
            print(answer)
            print("-" * 55)

        except Exception as error:

            print("\nError occurred:", str(error))


if __name__ == "__main__":

    main()