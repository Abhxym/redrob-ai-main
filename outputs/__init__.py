import csv
from pathlib import Path

DEFAULT_OUTPUT = Path("outputs/submission.csv")


def save(
    ranked_reasoned: list,
    output_path: Path = DEFAULT_OUTPUT,
    progress_callback=None,
) -> Path:
    """
    Write the top-100 candidates to a CSV file in challenge-spec format:
        candidate_id,rank,score,reasoning

    Args:
        ranked_reasoned: Output of reason() — list of candidate dicts,
                         each with 'candidate_id', 'final_score', and 'reasoning'.
        output_path:     Where to write the CSV.
        progress_callback: Optional callable(str).

    Returns:
        The resolved Path of the written file.
    """
    if progress_callback:
        progress_callback(f"Writing submission CSV to {output_path}...")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for rank_idx, cand in enumerate(ranked_reasoned, start=1):
        rows.append(
            {
                "candidate_id": cand["candidate_id"],
                "rank": rank_idx,
                "score": round(cand["final_score"], 4),
                "reasoning": cand.get("reasoning", ""),
            }
        )

    # Enforce non-increasing scores (fixes floating-point edge cases after rounding)
    for i in range(1, len(rows)):
        if rows[i]["score"] > rows[i - 1]["score"]:
            rows[i]["score"] = rows[i - 1]["score"]

    fieldnames = ["candidate_id", "rank", "score", "reasoning"]
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    if progress_callback:
        progress_callback(
            f"Saved {len(rows)} rows to {output_path} "
            f"(score range: {rows[0]['score']:.4f} - {rows[-1]['score']:.4f})"
        )

    return output_path.resolve()
