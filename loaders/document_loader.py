from pathlib import Path

from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader,
    Docx2txtLoader,
    CSVLoader,
    UnstructuredExcelLoader
)


def load_documents(folder="data"):

    documents = []

    supported_extensions = {
        ".txt", ".pdf", ".docx", ".csv", ".xlsx"
    }

    for file_path in Path(folder).rglob("*"):

        if not file_path.is_file():
            continue

        extension = file_path.suffix.lower()

        if extension not in supported_extensions:
            continue

        print(f"Loading: {file_path}")

        if extension == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )

        elif extension == ".pdf":
            loader = PyPDFLoader(str(file_path))

        elif extension == ".docx":
            loader = Docx2txtLoader(str(file_path))

        elif extension == ".csv":
            loader = CSVLoader(
                str(file_path),
                encoding="utf-8"
            )

        elif extension == ".xlsx":
            loader = UnstructuredExcelLoader(
                str(file_path),
                mode="elements"
            )

        else:
            continue

        loaded_documents = loader.load()

        for document in loaded_documents:
            document.metadata["source"] = str(file_path)

        documents.extend(loaded_documents)

    return documents