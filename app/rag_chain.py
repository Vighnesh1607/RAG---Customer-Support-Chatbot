"""
Core RAG chain: retriever (Chroma + HuggingFace embeddings) + generator (Ollama LLM).

This module exposes get_rag_chain() which returns a runnable chain, and
get_retriever() for use independently (e.g. by the RAGAS evaluation script).
"""
import sys

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from app.config import (
    VECTORSTORE_DIR,
    EMBEDDING_MODEL_NAME,
    OLLAMA_MODEL,
    OLLAMA_BASE_URL,
    LLM_TEMPERATURE,
    RETRIEVAL_K,
    COLLECTION_NAME,
)

SYSTEM_PROMPT = """You are a helpful customer support assistant for TechNova.
Answer the customer's question using ONLY the context provided below.

Rules:
- If the answer is not contained in the context, say "I'm not sure based on our \
current documentation — I'd recommend contacting support@technova.example for help \
with this." Do not make up an answer.
- Be concise and direct. Use plain language, not corporate jargon.
- If relevant, mention specific steps, settings paths, or numbers from the context exactly as given.
- Do not mention "the context" or "the documents" to the user — just answer naturally.

Context:
{context}
"""

PROMPT = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{question}"),
])


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def get_vectorstore():
    if not VECTORSTORE_DIR.exists():
        print(
            f"ERROR: Vector store not found at {VECTORSTORE_DIR}.\n"
            f"Run ingestion first: python -m app.ingest"
        )
        sys.exit(1)

    return Chroma(
        persist_directory=str(VECTORSTORE_DIR),
        embedding_function=get_embeddings(),
        collection_name=COLLECTION_NAME,
    )


def get_retriever(k: int = RETRIEVAL_K):
    vectorstore = get_vectorstore()
    return vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": k})


def get_llm():
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=LLM_TEMPERATURE,
    )


def format_docs(docs):
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def get_rag_chain(k: int = RETRIEVAL_K):
    """
    Returns a chain that takes {"question": str} and returns a string answer.
    Use get_rag_chain_with_sources() if you also need the retrieved chunks.
    """
    retriever = get_retriever(k=k)
    llm = get_llm()

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | PROMPT
        | llm
        | StrOutputParser()
    )
    return chain


def get_rag_chain_with_sources(k: int = RETRIEVAL_K):
    """
    Returns a function(question: str) -> {"answer": str, "source_documents": list[Document]}
    Useful for the UI (citing sources) and for RAGAS evaluation (needs retrieved contexts).
    """
    retriever = get_retriever(k=k)
    llm = get_llm()

    def run(question: str):
        docs = retriever.invoke(question)
        context = format_docs(docs)
        messages = PROMPT.format_messages(context=context, question=question)
        response = llm.invoke(messages)
        answer = response.content if hasattr(response, "content") else str(response)
        return {"answer": answer, "source_documents": docs}

    return run


if __name__ == "__main__":
    # Quick manual smoke test: python -m app.rag_chain "How do I reset my password?"
    question = sys.argv[1] if len(sys.argv) > 1 else "How do I reset my password?"
    rag = get_rag_chain_with_sources()
    result = rag(question)
    print("\nQUESTION:", question)
    print("\nANSWER:", result["answer"])
    print("\nSOURCES:")
    for i, doc in enumerate(result["source_documents"], 1):
        print(f"  [{i}] {doc.metadata.get('source', 'unknown')}")
