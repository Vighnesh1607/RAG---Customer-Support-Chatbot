"""
Evaluate the RAG chatbot using RAGAS metrics:
  - Faithfulness: does the answer stick to the retrieved context (no hallucination)?
  - Answer Relevancy: does the answer actually address the question?
  - Context Precision: are the retrieved chunks relevant to the question?
  - Context Recall: did retrieval find what was needed to answer correctly?

Uses the SAME local stack as the chatbot — Ollama as judge LLM, HuggingFace
embeddings — so no API key is required anywhere in this project.

Run with:
    python -m evaluation.evaluate_ragas

Output:
    evaluation/ragas_results.csv   (per-question scores)
    evaluation/ragas_summary.json  (aggregate scores)

Note: small local LLMs (e.g. llama3.2:3b) are noticeably weaker judges than
GPT-4-class models. Scores are still directionally useful for comparing
chunking/prompt/retrieval changes over time, but treat absolute numbers with
some skepticism. For higher-fidelity judging, swap OLLAMA_MODEL for a larger
local model (e.g. llama3.1:8b or qwen2.5:14b) in app/config.py.

Performance note: this script runs RAGAS with max_workers=1 (one judge call at
a time) because local Ollama instances can't handle the ~16 concurrent requests
RAGAS sends by default — that causes cascading TimeoutErrors and N/A scores.
Running sequentially is slower (expect 10-20+ minutes for 10 questions x 4
metrics on a CPU-only machine) but far more reliable. If you have a fast GPU
setup and Ollama keeps up fine, you can raise max_workers in run_ragas_evaluation().
"""
import json
import sys

import pandas as pd
from datasets import Dataset

from ragas import evaluate, EvaluationDataset
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.metrics import Faithfulness, AnswerRelevancy, ContextPrecision, ContextRecall
from ragas.run_config import RunConfig

from app.config import EVAL_DIR
from app.rag_chain import get_rag_chain_with_sources, get_llm, get_embeddings
from evaluation.eval_dataset import EVAL_QUESTIONS


def build_eval_rows():
    """Run the actual RAG pipeline on each eval question to collect answer + retrieved contexts."""
    print(f"Running RAG pipeline over {len(EVAL_QUESTIONS)} evaluation questions...")
    rag = get_rag_chain_with_sources()

    rows = []
    for i, item in enumerate(EVAL_QUESTIONS, 1):
        question = item["question"]
        ground_truth = item["ground_truth"]
        print(f"  [{i}/{len(EVAL_QUESTIONS)}] {question}")

        result = rag(question)
        answer = result["answer"]
        contexts = [doc.page_content for doc in result["source_documents"]]

        rows.append({
            "user_input": question,
            "response": answer,
            "retrieved_contexts": contexts,
            "reference": ground_truth,
        })
    return rows


def run_ragas_evaluation(rows):
    print("\nScoring with RAGAS (sequential, one call at a time, to avoid overwhelming local Ollama — this will take a while, possibly 10-20+ minutes)...")

    dataset = EvaluationDataset.from_list(rows)

    judge_llm = LangchainLLMWrapper(get_llm())
    judge_embeddings = LangchainEmbeddingsWrapper(get_embeddings())

    metrics = [
        Faithfulness(),
        AnswerRelevancy(),
        ContextPrecision(),
        ContextRecall(),
    ]

    # Local Ollama models (especially on CPU) are much slower than hosted APIs and
    # can't handle many parallel requests — the default RunConfig (16 concurrent
    # workers, 180s timeout) overwhelms Ollama and causes cascading TimeoutErrors.
    # max_workers=1 forces RAGAS to send judge calls one at a time; timeout=600
    # gives each call up to 10 minutes, which is generous for a 3B-class model.
    local_run_config = RunConfig(
        timeout=600,
        max_workers=1,
        max_retries=3,
        max_wait=30,
    )

    result = evaluate(
        dataset=dataset,
        metrics=metrics,
        llm=judge_llm,
        embeddings=judge_embeddings,
        run_config=local_run_config,
        raise_exceptions=False,  # don't kill the whole run if one question's judging fails
    )
    return result


def main():
    EVAL_DIR.mkdir(parents=True, exist_ok=True)

    rows = build_eval_rows()
    result = run_ragas_evaluation(rows)

    df = result.to_pandas()
    csv_path = EVAL_DIR / "ragas_results.csv"
    df.to_csv(csv_path, index=False)

    # Aggregate scores (mean per metric, ignoring NaNs from any failed judgments)
    metric_cols = [c for c in df.columns if c not in (
        "user_input", "response", "retrieved_contexts", "reference"
    )]
    summary = {col: round(float(df[col].mean(skipna=True)), 4) for col in metric_cols}

    summary_path = EVAL_DIR / "ragas_summary.json"
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    print("\n" + "=" * 60)
    print("RAGAS EVALUATION SUMMARY")
    print("=" * 60)
    for metric, score in summary.items():
        bar = "#" * int(score * 30) if pd.notna(score) else "?"
        print(f"  {metric:<20} {score if pd.notna(score) else 'N/A':<8} {bar}")
    print("=" * 60)
    print(f"Per-question results: {csv_path}")
    print(f"Summary JSON:         {summary_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()