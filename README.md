# TechNova Customer Support RAG Chatbot

A fully local Retrieval-Augmented Generation (RAG) customer support chatbot.
**No API keys, no paid services, no internet calls at inference time** — everything
runs on your machine using Ollama (LLM) and a HuggingFace sentence-transformer
(embeddings).

## Stack

| Layer            | Tool                                              |
|------------------|----------------------------------------------------------|
| Orchestration    | LangChain                                                 |
| LLM              | Ollama (`llama3.2` by default — swap for any local model) |
| Embeddings       | HuggingFace `sentence-transformers/all-MiniLM-L6-v2`      |
| Vector store     | ChromaDB (persisted to disk)                               |
| UI               | Streamlit chat interface                                   |
| Evaluation       | RAGAS (faithfulness, answer relevancy, context precision/recall) |

## Project Structure

```
rag-chatbot/
├── app/
│   ├── config.py          # all settings: models, paths, chunk size, etc.
│   ├── ingest.py          # builds the vector store from data/
│   ├── rag_chain.py       # the actual RAG pipeline (retriever + LLM)
│   └── chatbot_ui.py      # Streamlit chat UI
├── data/
│   ├── faq.md             # sample knowledge base (replace with your own docs)
│   └── policies.md
├── evaluation/
│   ├── eval_dataset.py    # 10 sample Q&A pairs with ground-truth answers
│   └── evaluate_ragas.py  # runs RAGAS metrics against your RAG pipeline
├── scripts/
│   ├── check_setup.py     # verifies Ollama + embeddings are working
│   ├── setup.sh           # one-shot setup for Mac/Linux
│   └── setup.ps1          # one-shot setup for Windows
├── vectorstore/            # Chroma DB gets created here (gitignored)
├── requirements.txt
└── .env.example
```

## Setup — Step by Step

### 1. Install Ollama (runs the LLM locally, no API key)

- **macOS**: `brew install ollama` or download from https://ollama.com/download
- **Windows**: download the installer from https://ollama.com/download
- **Linux**: `curl -fsSL https://ollama.com/install.sh | sh`

Start the Ollama service (the desktop app does this automatically on Mac/Windows;
on Linux run `ollama serve` in a separate terminal).

### 2. Pull a model

```bash
ollama pull llama3.2
```

This downloads a ~2GB model. If your machine is low on RAM/CPU, you can use a
smaller model instead — see "Swapping Models" below.

### 3. Install Python dependencies

You need **Python 3.10+**.

**Automatic (Mac/Linux):**
```bash
bash scripts/setup.sh
```
This single script creates the venv, installs everything, pulls the Ollama model,
runs the connectivity check, and builds the vector store. If you use this, skip to
step 6.

**Automatic (Windows PowerShell):**
```powershell
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
```

**Manual (any OS):**
```bash
python3 -m venv venv

# Activate it:
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Verify everything is connected

```bash
python scripts/check_setup.py
```

You should see `ALL CHECKS PASSED`. If Ollama checks fail, make sure `ollama serve`
is running and the model is pulled (step 2).

### 5. Build the vector store (ingest the knowledge base)

```bash
python -m app.ingest
```

This reads everything in `data/`, splits it into chunks, embeds it with the local
HuggingFace model, and saves it to `vectorstore/chroma_db/`. The first run downloads
the embedding model (~80MB) automatically — this also requires internet access once,
just for that download (Ollama and HuggingFace embeddings themselves run fully
offline after that).

### 6. Run the chatbot

```bash
streamlit run app/chatbot_ui.py
```

This opens a browser tab with the chat UI. Ask things like:
- "How do I reset my password?"
- "What's included in the Pro plan?"
- "Is my data encrypted?"

Each answer shows its source documents in an expandable "Sources" section.

### 7. Run RAGAS evaluation

```bash
python -m evaluation.evaluate_ragas
```

This runs 10 sample questions through your RAG pipeline and scores the results
on four RAGAS metrics. Results are saved to:
- `evaluation/ragas_results.csv` — per-question scores
- `evaluation/ragas_summary.json` — aggregate scores

**Note:** evaluation uses the same local Ollama model as a "judge," so it can take
a few minutes (each metric needs multiple LLM calls per question) and is run
serially with no API costs.

## Using Your Own Knowledge Base

Replace or add `.md`/`.txt` files in `data/`, then re-run:
```bash
python -m app.ingest
```
This rebuilds the vector store from scratch. There's no need to touch any other code.

## Swapping Models

All models are set in `app/config.py` (or override via `.env` — copy `.env.example`
to `.env` first).

**To use a different/smaller Ollama model** (e.g. if `llama3.2` is too slow on your
machine):
```bash
ollama pull phi3.5        # ~2.2GB, fast
# or
ollama pull qwen2.5:1.5b  # ~1GB, very fast, lower quality
```
Then set in `.env`:
```
OLLAMA_MODEL=phi3.5
```

**To use a different HuggingFace embedding model**, set `EMBEDDING_MODEL_NAME` in
`.env` to any sentence-transformers model, e.g. `BAAI/bge-small-en-v1.5`. After
changing it, re-run `python -m app.ingest` to rebuild the vector store (embeddings
from different models aren't compatible with each other).

## How It Works

1. **Ingestion** (`app/ingest.py`): documents in `data/` are split into ~500-character
   chunks with overlap, embedded using a local HuggingFace model, and stored in a
   persistent Chroma vector database.
2. **Retrieval** (`app/rag_chain.py`): when a question comes in, it's embedded with
   the same model and the top-K (default 4) most similar chunks are retrieved from
   Chroma.
3. **Generation** (`app/rag_chain.py`): the retrieved chunks are inserted into a
   prompt template along with the question, and sent to the local Ollama model,
   which is instructed to answer only from the provided context (reducing
   hallucination) and to say "I'm not sure" rather than make something up.
4. **Evaluation** (`evaluation/evaluate_ragas.py`): RAGAS measures:
   - **Faithfulness** — does the answer stay grounded in the retrieved context?
   - **Answer Relevancy** — does the answer actually address the question?
   - **Context Precision** — are the retrieved chunks relevant (not noisy)?
   - **Context Recall** — did retrieval surface everything needed to answer correctly
     (compared against the ground-truth answer)?

## Troubleshooting

| Problem | Fix |
|---|---|
| `ERROR: Vector store not found` | Run `python -m app.ingest` first |
| Ollama connection refused | Run `ollama serve` (Linux) or open the Ollama desktop app |
| `model not found` error from Ollama | Run `ollama pull llama3.2` (or your configured model) |
| Streamlit shows blank/old answers | Click "Clear chat" in the sidebar, or hard-refresh the browser |
| Ingestion is slow | Normal on first run (downloads embedding model). Subsequent runs are fast. |
| Answers are slow per question | Try a smaller Ollama model (see "Swapping Models") or reduce `RETRIEVAL_K` in `.env` |
| RAGAS scores look low/unstable | Small local LLMs are weaker judges than GPT-4-class models — scores are still useful for *relative* comparisons (e.g. before/after a prompt change), but treat absolute numbers loosely. Try a larger local model as judge if you have the hardware. |

## Notes on "No APIs" Constraint

Everything that runs per-query — retrieval, generation, and evaluation judging —
uses only local processes (Ollama on `localhost:11434`, an in-process HuggingFace
embedding model, and an on-disk Chroma database). The **only** network calls in this
project are one-time downloads on first use:
- `ollama pull <model>` downloads the LLM weights from Ollama's library
- the HuggingFace embedding model is auto-downloaded by `sentence-transformers` on
  first run

After those one-time downloads, you can disconnect from the internet entirely and
everything will keep working.
