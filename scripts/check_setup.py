"""
Quick smoke test — run this BEFORE the ingestion/UI/eval scripts to confirm:
  1. Ollama is running and the model is pulled
  2. The HuggingFace embedding model can be loaded

Run with:
    python scripts/check_setup.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import OLLAMA_MODEL, OLLAMA_BASE_URL, EMBEDDING_MODEL_NAME


def check_ollama():
    print(f"Checking Ollama at {OLLAMA_BASE_URL} ...")
    try:
        import requests
        resp = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        resp.raise_for_status()
        models = [m["name"] for m in resp.json().get("models", [])]
        print(f"  Ollama is running. Installed models: {models if models else '(none)'}")

        model_base = OLLAMA_MODEL.split(":")[0]
        if not any(m.split(":")[0] == model_base for m in models):
            print(
                f"  WARNING: '{OLLAMA_MODEL}' not found in installed models.\n"
                f"  Run: ollama pull {OLLAMA_MODEL}"
            )
            return False

        print(f"  '{OLLAMA_MODEL}' is available.")
        return True
    except Exception as e:
        print(
            f"  FAILED to reach Ollama: {e}\n"
            f"  Make sure Ollama is installed and running: ollama serve\n"
            f"  (On Mac/Windows, the Ollama desktop app runs this automatically.)"
        )
        return False


def check_embeddings():
    print(f"\nChecking HuggingFace embedding model '{EMBEDDING_MODEL_NAME}' ...")
    try:
        from langchain_huggingface import HuggingFaceEmbeddings
        emb = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL_NAME,
            model_kwargs={"device": "cpu"},
        )
        vec = emb.embed_query("test sentence")
        print(f"  Embedding model loaded OK. Vector dimension: {len(vec)}")
        return True
    except Exception as e:
        print(f"  FAILED to load embedding model: {e}")
        return False


def check_llm_generation():
    print(f"\nTesting a real generation call to '{OLLAMA_MODEL}' ...")
    try:
        from langchain_ollama import ChatOllama
        llm = ChatOllama(model=OLLAMA_MODEL, base_url=OLLAMA_BASE_URL, temperature=0.1)
        response = llm.invoke("Reply with exactly the word: OK")
        text = response.content if hasattr(response, "content") else str(response)
        print(f"  Got a response: {text.strip()[:100]}")
        return True
    except Exception as e:
        print(f"  FAILED to generate: {e}")
        return False


def main():
    print("=" * 60)
    print("SETUP CHECK")
    print("=" * 60)
    ok_ollama = check_ollama()
    ok_emb = check_embeddings()
    ok_gen = check_llm_generation() if ok_ollama else False

    print("\n" + "=" * 60)
    if ok_ollama and ok_emb and ok_gen:
        print("ALL CHECKS PASSED. You're ready to run:")
        print("  python -m app.ingest")
        print("  streamlit run app/chatbot_ui.py")
    else:
        print("SOME CHECKS FAILED. Fix the issues above before continuing.")
        sys.exit(1)
    print("=" * 60)


if __name__ == "__main__":
    main()
