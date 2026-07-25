"""
Central configuration for the RAG chatbot.
Change models/paths here — nothing else in the codebase should hardcode these.
"""
import os
from pathlib import Path

# --- Paths ---
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
VECTORSTORE_DIR = ROOT_DIR / "vectorstore" / "chroma_db"
EVAL_DIR = ROOT_DIR / "evaluation"

# --- Embedding model (HuggingFace, runs locally, no API key) ---
# all-MiniLM-L6-v2 is small (~80MB), fast on CPU, and good enough for FAQ-style retrieval.
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")

# --- LLM via Ollama (runs locally, no API key) ---
# Pull this model first with: ollama pull llama3.2
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.1"))

# --- Chunking ---
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "75"))

# --- Retrieval ---
RETRIEVAL_K = int(os.getenv("RETRIEVAL_K", "4"))

# --- Vector store collection name ---
COLLECTION_NAME = "customer_support_kb"
