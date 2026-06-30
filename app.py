"""
app.py — RedRob AI Recruiter Web Application (Flask)
"""

import csv
import gzip
import io
import json
import subprocess
import sys
import threading
import uuid
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_file

from main import DEFAULT_JD, load_candidates
from retrieval import retrieve
from ranking import rank as rank_candidates
from reasoning import reason
from outputs import save

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 512 * 1024 * 1024  # 512 MB

VALIDATE_SCRIPT = Path(
    "[PUB] India_runs_data_and_ai_challenge/"
    "India_runs_data_and_ai_challenge/validate_submission.py"
)

_jobs: dict[str, dict] = {}
_jobs_lock = threading.Lock()

_uploaded_candidates: list | None = None
_uploaded_count: int = 0
_uploaded_filename: str = ""
_uploaded_lock = threading.Lock()

TOTAL_STEPS = 5  # load → retrieve → rank → reason → save


# ---------------------------------------------------------------------------
# Dataset loading helpers
# ---------------------------------------------------------------------------

def _parse_upload(file_bytes: bytes, filename: str) -> list:
    """Parse uploaded bytes into a list of candidate dicts.
    Accepts: .json, .jsonl, .jsonl.gz, .gz
    """
    fname = filename.lower()

    if fname.endswith(".gz"):
        file_bytes = gzip.decompress(file_bytes)
        fname = fname[:-3]  # strip .gz, re-check inner extension

    text = file_bytes.decode("utf-8")

    # JSONL (one JSON object per line)
    if fname.endswith(".jsonl"):
        candidates = [json.loads(line) for line in text.splitlines() if line.strip()]
        return candidates

    # JSON array
    data = json.loads(text)
    if isinstance(data, list):
        return data
    raise ValueError("JSON file must be an array of candidate objects.")


# ---------------------------------------------------------------------------
# Background pipeline
# ---------------------------------------------------------------------------

def _run_pipeline_async(job_id: str, job_description: str, top_n: int) -> None:
    def log(msg: str) -> None:
        with _jobs_lock:
            _jobs[job_id]["logs"].append(msg)
        print(f"[{job_id[:8]}] {msg}", flush=True)

    def set_step(step: int) -> None:
        with _jobs_lock:
            _jobs[job_id]["step"] = step

    try:
        import time
        t_start = time.time()

        with _jobs_lock:
            _jobs[job_id]["status"] = "running"

        # Step 1 — Load
        set_step(1)
        with _uploaded_lock:
            if _uploaded_candidates is not None:
                candidates = _uploaded_candidates
                log(f"Using uploaded dataset: {len(candidates):,} candidates.")
            else:
                candidates = load_candidates()
                log(f"Loaded {len(candidates):,} candidates (sample dataset).")

        with _jobs_lock:
            _jobs[job_id]["dataset_count"] = len(candidates)

        # Step 2 — Retrieve
        set_step(2)
        top_k = min(300, len(candidates))
        retrieved = retrieve(job_description, candidates, top_k=top_k, progress_callback=log)
        with _jobs_lock:
            _jobs[job_id]["retrieved_count"] = len(retrieved)

        # Step 3 — Rank
        set_step(3)
        ranked = rank_candidates(job_description, retrieved, top_n=top_n, progress_callback=log)
        with _jobs_lock:
            _jobs[job_id]["ranked_count"] = len(ranked)

        # Step 4 — Reason
        set_step(4)
        reasoned = reason(job_description, ranked, progress_callback=log)

        # Step 5 — Save
        set_step(5)
        output_path = save(reasoned, progress_callback=log)

        # Build UI result list
        results = []
        for i, cand in enumerate(reasoned, start=1):
            raw = cand.get("raw_data", {})
            profile = raw.get("profile", {})
            signals = raw.get("redrob_signals", {})
            edu = raw.get("education", [])
            certs = raw.get("certifications", [])
            skills_list = raw.get("skills", [])

            tier_map = {"tier_1": "Tier 1", "tier_2": "Tier 2",
                        "tier_3": "Tier 3", "tier_4": "Tier 4", "unknown": "-"}
            best_tier = max(
                (tier_map.get(e.get("tier", "unknown"), "-") for e in edu),
                key=lambda t: {"Tier 1": 4, "Tier 2": 3, "Tier 3": 2, "Tier 4": 1, "-": 0}.get(t, 0),
            ) if edu else "-"

            salary = signals.get("expected_salary_range_inr_lpa", {})
            sal_min = min(salary.get("min", 0), salary.get("max", 0))
            sal_max = max(salary.get("min", 0), salary.get("max", 0))

            languages = raw.get("languages", [])
            lang_str = ", ".join(
                l.get("language", "") if isinstance(l, dict) else str(l)
                for l in languages[:4]
            )

            results.append({
                "rank": i,
                "candidate_id": cand["candidate_id"],
                "name": profile.get("anonymized_name", "-"),
                "title": profile.get("current_title", "-"),
                "company": profile.get("current_company", "-"),
                "location": f"{profile.get('location', '')}, {profile.get('country', '')}".strip(", "),
                "yoe": round(profile.get("years_of_experience", 0), 1),
                "score": round(cand["final_score"], 4),
                "reasoning": cand.get("reasoning", ""),
                "summary": profile.get("summary", ""),
                "skills": [s["name"] for s in skills_list[:12]],
                "education": [
                    f"{e.get('degree','')}, {e.get('field_of_study','')}, {e.get('institution','')}".strip(", ")
                    for e in edu
                ],
                "languages": lang_str,
                "certifications": [
                    c.get("name", str(c)) if isinstance(c, dict) else str(c)
                    for c in certs[:6]
                ],
                "expected_salary": f"{sal_min:.1f}-{sal_max:.1f} LPA" if sal_max > 0 else "-",
                "open_to_work": signals.get("open_to_work_flag", False),
                "notice_days": signals.get("notice_period_days", 0),
                "work_mode": signals.get("preferred_work_mode", "-"),
                "response_rate": round(signals.get("recruiter_response_rate", 0) * 100, 1),
                "interview_rate": round(signals.get("interview_completion_rate", 0) * 100, 1),
                "github_score": signals.get("github_activity_score", -1),
                "profile_completeness": round(signals.get("profile_completeness_score", 0), 1),
                "education_tier": best_tier,
                "breakdown": cand.get("score_breakdown", {}),
            })

        elapsed = round(time.time() - t_start, 2)
        with _jobs_lock:
            _jobs[job_id]["results"] = results
            _jobs[job_id]["output_path"] = str(output_path)
            _jobs[job_id]["status"] = "done"
            _jobs[job_id]["elapsed"] = elapsed

        log(f"Pipeline complete. {len(results)} candidates ranked in {elapsed}s.")

    except Exception as exc:
        import traceback
        with _jobs_lock:
            _jobs[job_id]["status"] = "error"
            _jobs[job_id]["error"] = str(exc)
        log(f"Error: {exc}")
        log(traceback.format_exc())


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    """Health check endpoint for monitoring"""
    return jsonify({
        "status": "healthy",
        "service": "RedRob AI Recruiter",
        "version": "1.0.0"
    })


@app.route("/api/default-jd")
def api_default_jd():
    return jsonify({"jd": DEFAULT_JD})


@app.route("/api/dataset-info")
def api_dataset_info():
    with _uploaded_lock:
        if _uploaded_candidates is not None:
            return jsonify({
                "count": _uploaded_count,
                "source": "uploaded",
                "filename": _uploaded_filename,
            })
    try:
        default = load_candidates()
        return jsonify({"count": len(default), "source": "sample", "filename": "sample_candidates.json"})
    except Exception:
        return jsonify({"count": 0, "source": "none", "filename": ""})


@app.route("/api/upload-dataset", methods=["POST"])
def api_upload_dataset():
    global _uploaded_candidates, _uploaded_count, _uploaded_filename
    if "file" not in request.files:
        return jsonify({"error": "No file provided."}), 400

    f = request.files["file"]
    filename = f.filename or ""
    fname_lower = filename.lower()

    allowed = fname_lower.endswith((".json", ".jsonl", ".jsonl.gz", ".gz"))
    if not allowed:
        return jsonify({"error": "Unsupported file type. Upload .json, .jsonl, .jsonl.gz, or .gz"}), 400

    try:
        file_bytes = f.read()
        candidates = _parse_upload(file_bytes, filename)
    except Exception as e:
        return jsonify({"error": f"Failed to parse file: {e}"}), 400

    if not candidates:
        return jsonify({"error": "File contains no candidates."}), 400

    sample = candidates[0]
    if not isinstance(sample, dict) or "candidate_id" not in sample:
        return jsonify({"error": "Each candidate must have a 'candidate_id' field."}), 400

    with _uploaded_lock:
        _uploaded_candidates = candidates
        _uploaded_count = len(candidates)
        _uploaded_filename = filename

    return jsonify({
        "count": len(candidates),
        "filename": filename,
        "message": f"Loaded {len(candidates):,} candidates from {filename}.",
    })


@app.route("/api/reset-dataset", methods=["POST"])
def api_reset_dataset():
    global _uploaded_candidates, _uploaded_count, _uploaded_filename
    with _uploaded_lock:
        _uploaded_candidates = None
        _uploaded_count = 0
        _uploaded_filename = ""
    try:
        default = load_candidates()
        return jsonify({"count": len(default), "source": "sample"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/run", methods=["POST"])
def api_run():
    data = request.get_json(force=True)
    jd = (data.get("job_description") or "").strip()
    top_n = max(1, min(100, int(data.get("top_n", 100))))

    if not jd:
        return jsonify({"error": "job_description is required."}), 400

    job_id = str(uuid.uuid4())
    with _jobs_lock:
        _jobs[job_id] = {
            "id": job_id, "status": "queued", "step": 0,
            "logs": [], "results": [], "output_path": None,
            "error": None, "dataset_count": 0,
            "retrieved_count": 0, "ranked_count": 0, "elapsed": 0,
        }

    threading.Thread(
        target=_run_pipeline_async,
        args=(job_id, jd, top_n),
        daemon=True,
    ).start()

    return jsonify({"job_id": job_id})


@app.route("/api/status/<job_id>")
def api_status(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job:
        return jsonify({"error": "Job not found"}), 404
    return jsonify({
        "status": job["status"],
        "step": job["step"],
        "total_steps": TOTAL_STEPS,
        "logs": job["logs"],
        "error": job.get("error"),
        "dataset_count": job.get("dataset_count", 0),
        "retrieved_count": job.get("retrieved_count", 0),
        "ranked_count": job.get("ranked_count", 0),
        "elapsed": job.get("elapsed", 0),
    })


@app.route("/api/results/<job_id>")
def api_results(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job:
        return jsonify({"error": "Job not found"}), 404
    return jsonify({"results": job.get("results", [])})


@app.route("/api/download/<job_id>")
def api_download(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job or not job.get("output_path"):
        return jsonify({"error": "No output available."}), 404
    path = Path(job["output_path"])
    if not path.exists():
        return jsonify({"error": "Output file missing on disk."}), 404
    return send_file(
        str(path.resolve()),
        as_attachment=True,
        download_name="submission.csv",
        mimetype="text/csv",
    )


@app.route("/api/validate/<job_id>")
def api_validate(job_id: str):
    with _jobs_lock:
        job = _jobs.get(job_id)
    if not job or not job.get("output_path"):
        return jsonify({"error": "No output to validate."}), 404

    result = subprocess.run(
        [sys.executable, str(VALIDATE_SCRIPT.resolve()), job["output_path"]],
        capture_output=True, text=True, cwd=str(Path.cwd()),
    )

    csv_rows = 0
    try:
        with open(job["output_path"], newline="", encoding="utf-8") as cf:
            csv_rows = sum(1 for _ in csv.reader(cf)) - 1
    except Exception:
        pass

    return jsonify({
        "valid": result.returncode == 0,
        "stdout": result.stdout.strip(),
        "stderr": result.stderr.strip(),
        "returncode": result.returncode,
        "csv_rows": csv_rows,
        "ranked_count": job.get("ranked_count", 0),
    })


if __name__ == "__main__":
    port = int(__import__("os").environ.get("PORT", 7860))
    print(f"RedRob AI Recruiter — http://localhost:{port}")
    app.run(debug=False, host="0.0.0.0", port=port, threaded=True)
