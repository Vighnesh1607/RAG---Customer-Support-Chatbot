"""
Ingest documents from data/ into a persistent Chroma vector store.

Run this once after adding/changing files in data/:
    python -m app.ingest

Uses a local HuggingFace embedding model — no API key required.
"""
import sys
from pathlib import Path

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

from app.config import (
    DATA_DIR,
    VECTORSTORE_DIR,
    EMBEDDING_MODEL_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    COLLECTION_NAME,
)


def load_documents():
    """Load all .md and .txt files from the data directory."""
    if not DATA_DIR.exists() or not any(DATA_DIR.iterdir()):
        print(f"ERROR: No files found in {DATA_DIR}. Add .md or .txt files there first.")
        sys.exit(1)

    loader = DirectoryLoader(
        str(DATA_DIR),
        glob="**/*.md",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
        show_progress=True,
    )
    docs = loader.load()

    txt_loader = DirectoryLoader(
        str(DATA_DIR),
        glob="**/*.txt",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
        show_progress=True,
    )
    docs += txt_loader.load()

    if not docs:
        print(f"ERROR: No .md or .txt documents could be loaded from {DATA_DIR}.")
        sys.exit(1)

    return docs


def chunk_documents(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n## ", "\n### ", "\n\n", "\n", ". ", " ", ""],
    )
    chunks = splitter.split_documents(docs)
    return chunks


def build_vectorstore(chunks):
    print(f"Loading embedding model '{EMBEDDING_MODEL_NAME}' (first run downloads it, ~80MB)...")
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    VECTORSTORE_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Embedding {len(chunks)} chunks and writing to {VECTORSTORE_DIR} ...")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(VECTORSTORE_DIR),
        collection_name=COLLECTION_NAME,
    )
    return vectorstore


def main():
    print("=" * 60)
    print("INGESTION: Building vector store from knowledge base")
    print("=" * 60)

    docs = load_documents()
    print(f"Loaded {len(docs)} document(s) from {DATA_DIR}")

    chunks = chunk_documents(docs)
    print(f"Split into {len(chunks)} chunks (size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})")

    build_vectorstore(chunks)

    print("=" * 60)
    print(f"Done. Vector store persisted at: {VECTORSTORE_DIR}")
    print("You can now run the chatbot with: streamlit run app/chatbot_ui.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
