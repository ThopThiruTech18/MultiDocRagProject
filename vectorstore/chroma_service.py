from pathlib import Path

import chromadb

from langchain_chroma import Chroma

from embeddings.embedding_service import get_embeddings

from config.settings import (
    CHROMA_DB_PATH,
    COLLECTION_NAME
)


def create_vectorstore(documents):

    Path(CHROMA_DB_PATH).mkdir(
        parents=True,
        exist_ok=True
    )

    # Starter-project approach:
    # rebuild the collection from the current data folder.
    client = chromadb.PersistentClient(
        path=CHROMA_DB_PATH
    )

    try:
        client.delete_collection(
            name=COLLECTION_NAME
        )
    except Exception:
        pass

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=get_embeddings(),
        persist_directory=CHROMA_DB_PATH,
        collection_name=COLLECTION_NAME
    )

    return vectorstore