from langchain_groq import ChatGroq

from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import RunnablePassthrough

from config.settings import (
    GROQ_API_KEY,
    LLM_MODEL
)

from config.prompt_template import prompt


def build_rag_chain(retriever):

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Configure it in .env"
        )

    if GROQ_API_KEY == "PASTE_YOUR_GROQ_API_KEY_HERE":
        raise ValueError(
            "Replace the placeholder in .env with your Groq API key."
        )

    llm = ChatGroq(
        model=LLM_MODEL,
        temperature=0,
        api_key=GROQ_API_KEY
    )

    def format_documents(documents):

        formatted_text = []

        for document in documents:

            source = document.metadata.get(
                "source",
                "Unknown"
            )

            formatted_text.append(
                f"Source: {source}\n"
                f"{document.page_content}"
            )

        return "\n\n".join(formatted_text)

    rag_chain = (
        {
            "context": retriever | format_documents,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain
