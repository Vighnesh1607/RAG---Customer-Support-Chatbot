"""
Streamlit chat UI for the TechNova customer support RAG chatbot.

Run with:
    streamlit run app/chatbot_ui.py
"""
import sys
from pathlib import Path

# Allow running as `streamlit run app/chatbot_ui.py` from project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from app.config import VECTORSTORE_DIR, OLLAMA_MODEL
from app.rag_chain import get_rag_chain_with_sources

st.set_page_config(page_title="TechNova Support Bot", page_icon="💬", layout="centered")

st.title("💬 TechNova Customer Support")
st.caption(f"RAG-powered • Local LLM: `{OLLAMA_MODEL}` (Ollama) • No API keys used")

# --- Guard: vector store must exist ---
if not VECTORSTORE_DIR.exists():
    st.error(
        "Vector store not found. Run ingestion first:\n\n"
        "```\npython -m app.ingest\n```\n\nThen restart this app."
    )
    st.stop()


@st.cache_resource(show_spinner="Loading RAG pipeline (embeddings + Ollama)...")
def load_pipeline():
    try:
        return get_rag_chain_with_sources()
    except Exception as e:
        return e


pipeline = load_pipeline()

if isinstance(pipeline, Exception):
    st.error(
        f"Couldn't connect to the RAG pipeline: {pipeline}\n\n"
        "Make sure Ollama is running (`ollama serve`) and the model is pulled "
        f"(`ollama pull {OLLAMA_MODEL}`)."
    )
    st.stop()

# --- Chat state ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm the TechNova support assistant. Ask me anything about your account, billing, features, or troubleshooting."}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            with st.expander("Sources"):
                for i, src in enumerate(msg["sources"], 1):
                    st.markdown(f"**[{i}] {src['source']}**")
                    st.text(src["snippet"])

# --- Chat input ---
if question := st.chat_input("Type your question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = pipeline(question)
                answer = result["answer"]
                sources = [
                    {
                        "source": Path(doc.metadata.get("source", "unknown")).name,
                        "snippet": doc.page_content[:300] + ("..." if len(doc.page_content) > 300 else ""),
                    }
                    for doc in result["source_documents"]
                ]
            except Exception as e:
                answer = f"Sorry, something went wrong: {e}"
                sources = []

        st.markdown(answer)
        if sources:
            with st.expander("Sources"):
                for i, src in enumerate(sources, 1):
                    st.markdown(f"**[{i}] {src['source']}**")
                    st.text(src["snippet"])

    st.session_state.messages.append({"role": "assistant", "content": answer, "sources": sources})

with st.sidebar:
    st.header("About")
    st.markdown(
        "This chatbot answers questions using **only** the TechNova knowledge base "
        "via Retrieval-Augmented Generation (RAG).\n\n"
        "**Stack:**\n"
        "- LangChain (orchestration)\n"
        "- ChromaDB (vector store)\n"
        "- HuggingFace `all-MiniLM-L6-v2` (embeddings)\n"
        f"- Ollama `{OLLAMA_MODEL}` (local LLM, no API key)\n"
    )
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
