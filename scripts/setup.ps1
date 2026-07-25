# One-shot setup for Windows (PowerShell).
# Usage: powershell -ExecutionPolicy Bypass -File scripts\setup.ps1

$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

Write-Host "============================================================"
Write-Host "1. Creating Python virtual environment (.\venv)"
Write-Host "============================================================"
python -m venv venv

Write-Host "============================================================"
Write-Host "2. Activating venv and installing dependencies"
Write-Host "============================================================"
. .\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt

Write-Host "============================================================"
Write-Host "3. Checking Ollama connectivity"
Write-Host "============================================================"
$ollama = Get-Command ollama -ErrorAction SilentlyContinue
if (-not $ollama) {
    Write-Host "Ollama is not installed. Download it from https://ollama.com/download"
    exit 1
}

Write-Host "Pulling the default model (llama3.2) if not already present..."
ollama pull llama3.2

python scripts\check_setup.py

Write-Host "============================================================"
Write-Host "4. Building the vector store from data/"
Write-Host "============================================================"
python -m app.ingest

Write-Host "============================================================"
Write-Host "SETUP COMPLETE"
Write-Host "============================================================"
Write-Host "Activate the venv in new terminals with:"
Write-Host "  .\venv\Scripts\Activate.ps1"
Write-Host ""
Write-Host "Run the chatbot with:"
Write-Host "  streamlit run app\chatbot_ui.py"
Write-Host ""
Write-Host "Run RAGAS evaluation with:"
Write-Host "  python -m evaluation.evaluate_ragas"
Write-Host "============================================================"
