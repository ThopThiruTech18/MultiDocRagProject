from loaders.document_loader import load_documents

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from vectorstore.chroma_service import create_vectorstore


def initialize_documents():

    print("\nSTEP 1: Loading documents...")

    documents = load_documents("data")

    if not documents:
        raise ValueError(
            "No supported documents found in data folder."
        )

    print(
        "Total loaded documents/pages:",
        len(documents)
    )

    print("\nSTEP 2: Splitting documents...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(
        documents
    )

    print(
        "Total chunks created:",
        len(chunks)
    )

    print("\nSTEP 3: Creating Chroma vector database...")

    vectorstore = create_vectorstore(chunks)

    print("Documents stored successfully.")

    return vectorstore