"""
main.py — RedRob AI Recruiter Pipeline (CLI entry point)

Usage:
    # Use the built-in default job description:
    python main.py

    # Provide a job description as a command-line argument:
    python main.py --jd "We are looking for a Senior ML Engineer with 3+ years..."

    # Read the job description from a text file:
    python main.py --jd-file job_description.txt

    # Limit output to a different number of candidates:
    python main.py --top 50
"""

import json
import argparse
from pathlib import Path

from retrieval import retrieve
from ranking import rank as rank_candidates
from reasoning import reason
from outputs import save

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

RAW_DATA_JSONL_GZ = Path("candidates.jsonl.gz")
RAW_DATA_JSONL    = Path("candidates.jsonl")
RAW_DATA_PATH = Path(
    "[PUB] India_runs_data_and_ai_challenge/"
    "India_runs_data_and_ai_challenge/sample_candidates.json"
)

DEFAULT_JD = """
Senior Machine Learning Engineer

We are building the next generation of AI-powered recruiting tools at Redrob
and are looking for a Senior ML Engineer to join our core AI team.

Requirements:
- 3+ years of hands-on machine learning or AI engineering experience.
- Strong Python skills with production-quality, well-tested code.
- Solid experience with NLP, LLMs, and transformer-based models (BERT, GPT, etc.).
- Familiarity with RAG (Retrieval-Augmented Generation) pipelines, vector databases
  (FAISS, Milvus, Qdrant), and embedding models (sentence-transformers).
- Experience deploying ML models to production: MLOps, model serving, CI/CD for ML.
- Comfortable with at least one major cloud platform: AWS, GCP, or Azure.
- Experience with data engineering tools (Spark, Airflow, dbt, Kafka) is a plus.
- Active open-source contributions or a strong GitHub profile are highly valued.

Nice to have:
- Experience fine-tuning LLMs with LoRA / PEFT.
- Background in recommendation systems, search ranking, or information retrieval.
- Familiarity with Weights & Biases, MLflow, or KubeFlow for experiment tracking.
- Experience with Hugging Face Hub / Transformers library.

We offer a competitive salary (20-40 LPA INR), hybrid/remote work options,
and a fast-moving, collaborative team environment.
""".strip()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _print(msg: str) -> None:
    try:
        print(msg, flush=True)
    except UnicodeEncodeError:
        # Fallback for Windows console encoding issues
        safe_msg = msg.encode('ascii', 'replace').decode('ascii')
        print(safe_msg, flush=True)


def load_candidates(path: Path = None) -> list:
    import gzip
    # Auto-detect: real dataset > jsonl > sample
    if path is None:
        if RAW_DATA_JSONL_GZ.exists():
            path = RAW_DATA_JSONL_GZ
        elif RAW_DATA_JSONL.exists():
            path = RAW_DATA_JSONL
        else:
            path = RAW_DATA_PATH
            _print("⚠️  Using sample data (50 candidates). Place candidates.jsonl.gz in project root for full 100K dataset.")
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    elif path.suffix == ".jsonl":
        with open(path, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------


def run_pipeline(
    job_description: str,
    candidates: list | None = None,
    top_n: int = 100,
) -> Path:
    """
    Executes the full 4-step pipeline and returns the path to the output CSV.

    Steps:
      1. Retrieve  — semantic search via FAISS (narrows 5,000 → top 300)
      2. Rank      — multi-signal composite scoring
      3. Reason    — generate one-line explanation per candidate
      4. Save      — write submission.csv
    """
    if candidates is None:
        _print("📂 Loading candidate data from disk...")
        candidates = load_candidates()
        _print(f"   Loaded {len(candidates)} candidates.")

    # Step 1 — Retrieval
    _print("\n[1/4] 🔍 RETRIEVAL")
    retrieved = retrieve(job_description, candidates, top_k=300, progress_callback=_print)

    # Step 2 — Ranking
    _print(f"\n[2/4] ⚖️  RANKING ({len(retrieved)} candidates)")
    ranked = rank_candidates(job_description, retrieved, top_n=top_n, progress_callback=_print)

    # Step 3 — Reasoning
    _print(f"\n[3/4] 💬 REASONING ({len(ranked)} candidates)")
    reasoned = reason(job_description, ranked, progress_callback=_print)

    # Step 4 — Save
    _print("\n[4/4] 💾 SAVING")
    output_path = save(reasoned, progress_callback=_print)

    _print(f"\n{'='*60}")
    _print(f"✅  Pipeline complete!")
    _print(f"    Output: {output_path}")
    _print(f"    Top candidate: {reasoned[0]['candidate_id']} "
           f"(score={reasoned[0]['final_score']:.4f})")
    _print(f"{'='*60}\n")

    return output_path


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="RedRob AI Recruiter — rank candidates against a job description",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--jd",
        type=str,
        default=None,
        help="Job description as a plain-text string.",
    )
    parser.add_argument(
        "--jd-file",
        type=str,
        default=None,
        help="Path to a .txt file containing the job description.",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=100,
        help="Number of top candidates to include in the output (default: 100).",
    )
    args = parser.parse_args()

    if args.jd:
        jd = args.jd
    elif args.jd_file:
        with open(args.jd_file, encoding="utf-8") as f:
            jd = f.read()
        _print(f"   Using JD from file: {args.jd_file}")
    else:
        jd = DEFAULT_JD
        _print("ℹ️  No --jd or --jd-file provided. Using the built-in default job description.\n")

    run_pipeline(jd, top_n=args.top)
