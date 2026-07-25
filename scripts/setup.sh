#!/usr/bin/env bash
# One-shot setup for Linux/macOS.
# Usage: bash scripts/setup.sh
set -e

cd "$(dirname "$0")/.."

echo "============================================================"
echo "1. Creating Python virtual environment (./venv)"
echo "============================================================"
python3 -m venv venv

echo "============================================================"
echo "2. Activating venv and installing dependencies"
echo "============================================================"
# shellcheck disable=SC1091
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "============================================================"
echo "3. Checking Ollama connectivity"
echo "============================================================"
if ! command -v ollama &> /dev/null; then
    echo "Ollama is not installed. Install it first:"
    echo "  macOS:  brew install ollama   (or download from https://ollama.com/download)"
    echo "  Linux:  curl -fsSL https://ollama.com/install.sh | sh"
    exit 1
fi

echo "Pulling the default model (llama3.2) if not already present..."
ollama pull llama3.2 || true

python3 scripts/check_setup.py

echo "============================================================"
echo "4. Building the vector store from data/"
echo "============================================================"
python3 -m app.ingest

echo "============================================================"
echo "SETUP COMPLETE"
echo "============================================================"
echo "Activate the venv in new terminals with:"
echo "  source venv/bin/activate"
echo ""
echo "Run the chatbot with:"
echo "  streamlit run app/chatbot_ui.py"
echo ""
echo "Run RAGAS evaluation with:"
echo "  python -m evaluation.evaluate_ragas"
echo "============================================================"
