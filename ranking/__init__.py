"""
ranking/__init__.py

Multi-signal composite scoring for retrieved candidates.

Score = weighted_sum(semantic, skills, experience, behavioral, education)
      * availability_multiplier
      + bonus (GitHub activity + skill assessments + verified identity)

All sub-scores are clamped to [0, 1].  Final score is also clamped to [0, 1].
"""

import re
import math

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

PROFICIENCY_SCORE = {
    "beginner": 0.25,
    "intermediate": 0.50,
    "advanced": 0.75,
    "expert": 1.00,
}

TIER_SCORE = {
    "tier_1": 1.00,   # IIT / IISc / top global
    "tier_2": 0.75,   # NIT / SRM / Anna
    "tier_3": 0.50,   # Good private colleges
    "tier_4": 0.30,   # Local / unknown colleges
    "unknown": 0.40,
}

# Weight of each component in the composite score
WEIGHTS = {
    "semantic":    0.35,
    "skills":      0.25,
    "experience":  0.15,
    "behavioral":  0.15,
    "education":   0.10,
}

# ---------------------------------------------------------------------------
# Sub-score functions
# ---------------------------------------------------------------------------


def _extract_required_skills(job_description: str) -> list[str]:
    """
    Simple keyword extraction: returns a deduplicated list of skill tokens
    found in the JD.  Ordered so that longer / more specific terms are matched first.
    """
    KNOWN_SKILLS = [
        # ML / AI
        "machine learning", "deep learning", "nlp", "natural language processing",
        "computer vision", "llm", "large language model", "rag", "retrieval augmented",
        "fine-tuning", "fine tuning", "pytorch", "tensorflow", "keras",
        "hugging face", "transformers", "bert", "gpt", "embeddings",
        "recommendation systems", "object detection", "image classification",
        "speech recognition", "tts", "generative ai", "stable diffusion",
        "reinforcement learning", "mlops", "model deployment",
        "faiss", "vector database", "milvus", "qdrant",
        "weights & biases", "wandb", "kubeflow", "mlflow",
        "lora", "peft", "bitsandbytes", "prompt engineering",
        # Data engineering
        "spark", "pyspark", "kafka", "airflow", "hadoop", "databricks",
        "snowflake", "bigquery", "dbt", "data pipelines", "etl",
        "pandas", "numpy", "scikit-learn", "sklearn",
        # Cloud
        "aws", "gcp", "azure", "google cloud", "amazon web services",
        "s3", "ec2", "lambda", "sagemaker", "vertex ai",
        # DevOps / infra
        "kubernetes", "docker", "terraform", "ci/cd", "devops",
        "git", "github", "gitlab", "jenkins", "argocd",
        "prometheus", "grafana", "elasticsearch", "opensearch",
        # Languages
        "python", "java", "javascript", "typescript", "go", "rust",
        "c++", "scala", "r", "julia",
        # Backend / web
        "fastapi", "flask", "django", "spring boot", "node.js",
        "graphql", "grpc", "rest api", "rest apis", "postgresql",
        "mysql", "mongodb", "redis", "cassandra",
        # Frontend
        "react", "angular", "vue", "next.js", "svelte",
        # General
        "sql", "nosql", "agile", "scrum", "api",
        "project management", "excel", "powerpoint", "tableau",
    ]

    jd_lower = job_description.lower()
    found = []
    for skill in sorted(KNOWN_SKILLS, key=len, reverse=True):
        if skill in jd_lower and skill not in found:
            found.append(skill)
    return found


def _skill_score(candidate_raw: dict, required_skills: list[str]) -> float:
    """
    0-1 score based on skill match against the job description.
    Accounts for proficiency level, endorsement count, and usage duration.
    """
    skills = candidate_raw.get("skills", [])
    if not skills:
        return 0.0

    if not required_skills:
        # No required skills extracted — fall back to raw profile quality
        avg_prof = sum(PROFICIENCY_SCORE.get(s.get("proficiency", "beginner"), 0.25) for s in skills)
        return min(avg_prof / max(len(skills), 1), 1.0)

    matched_score = 0.0
    for skill in skills:
        skill_name = skill["name"].lower()
        for req in required_skills:
            if req in skill_name or skill_name in req or any(
                part in skill_name for part in req.split() if len(part) > 3
            ):
                prof = PROFICIENCY_SCORE.get(skill.get("proficiency", "beginner"), 0.25)
                # Endorsement bonus (log-scaled, max 0.25)
                endorse_bonus = min(math.log1p(skill.get("endorsements", 0)) / math.log1p(100), 0.25)
                # Duration bonus (proxy for depth; max 0.10 at 48+ months)
                duration_bonus = min(skill.get("duration_months", 0) / 480, 0.10)
                matched_score += prof + endorse_bonus + duration_bonus
                break  # Count each candidate skill at most once

    # Also score skill assessment scores if available
    assessments = candidate_raw.get("redrob_signals", {}).get("skill_assessment_scores", {})
    for skill_name, score_val in assessments.items():
        for req in required_skills:
            if req in skill_name.lower() or skill_name.lower() in req:
                matched_score += 0.3 * (score_val / 100)
                break

    max_possible = len(required_skills) * 1.60  # max per skill: 1.0 prof + 0.25 endorse + 0.10 dur + 0.25 assessment
    return min(matched_score / max(max_possible, 1), 1.0)


def _experience_score(candidate_raw: dict, job_description: str) -> float:
    """
    0-1 score based on years-of-experience fit.
    Under-experienced candidates are penalised; slightly over-experienced candidates
    get a small discount (overqualified risk).
    """
    profile = candidate_raw.get("profile", {})
    yoe = profile.get("years_of_experience", 0)

    # Heuristic: extract required experience from JD
    req_yoe = 3  # safe default
    patterns = [
        r"(\d+)\+?\s*(?:to|-)\s*(\d+)\s*years?",        # "3 to 7 years"
        r"(\d+)\+?\s*years?\s+of\s+(?:relevant\s+)?experience",
        r"(?:minimum|at\s+least|>)\s*(\d+)\s*years?",
        r"(\d+)\+\s*yrs?",
    ]
    for pat in patterns:
        m = re.search(pat, job_description, re.IGNORECASE)
        if m:
            req_yoe = int(m.group(1))
            break

    if yoe >= req_yoe:
        if req_yoe > 0 and yoe > req_yoe * 2.5:
            return 0.80  # Slight penalty for extreme overqualification
        return 1.0
    else:
        return max(yoe / max(req_yoe, 1), 0.05)


def _behavioral_score(signals: dict) -> float:
    """
    0-1 composite from platform engagement signals.
    """
    score = 0.0

    # Recruiter response rate (0-1) — weight 0.30
    rr = signals.get("recruiter_response_rate", 0.0)
    score += 0.30 * rr

    # Interview completion rate (0-1) — weight 0.25
    ir = signals.get("interview_completion_rate", 0.0)
    score += 0.25 * ir

    # Offer acceptance rate — -1 means "no history" → treat as neutral 0.5
    oar = signals.get("offer_acceptance_rate", -1.0)
    score += 0.20 * (oar if oar >= 0 else 0.50)

    # Profile completeness (0-100 → 0-1) — weight 0.15
    completeness = signals.get("profile_completeness_score", 0.0) / 100.0
    score += 0.15 * completeness

    # Open-to-work flag — weight 0.10
    score += 0.10 * (1.0 if signals.get("open_to_work_flag", False) else 0.30)

    return min(score, 1.0)


def _education_score(education: list) -> float:
    """
    0-1 score based on the best institution tier across all degrees.
    """
    if not education:
        return 0.35
    best = max(
        TIER_SCORE.get(edu.get("tier", "unknown"), 0.40)
        for edu in education
    )
    return best


def _availability_multiplier(signals: dict) -> float:
    """
    Multiplicative factor (0.60-1.0) penalising candidates who aren't currently
    available or have very long notice periods.
    """
    notice = signals.get("notice_period_days", 90)
    open_to_work = signals.get("open_to_work_flag", False)

    # Notice period: 0 days → 1.0, 180 days → 0.65
    notice_factor = max(1.0 - (notice / 540.0), 0.65)

    # Open-to-work: not open → 10% penalty
    otw_factor = 1.0 if open_to_work else 0.90

    return notice_factor * otw_factor


def _bonus_score(signals: dict) -> float:
    """
    Small non-weighted bonus (max ~0.12) from GitHub, assessments, and identity verification.
    Added on top of the weighted composite after it is multiplied by availability.
    """
    bonus = 0.0

    # GitHub activity: -1 = not linked (skip); 0-100 → max 0.05 bonus
    github = signals.get("github_activity_score", -1.0)
    if github > 0:
        bonus += 0.05 * (github / 100.0)

    # Skill assessments: average score 0-100 → max 0.05 bonus
    assessments = signals.get("skill_assessment_scores", {})
    if assessments:
        avg_assessment = sum(assessments.values()) / len(assessments)
        bonus += 0.05 * (avg_assessment / 100.0)

    # Verified identity: email + phone → 0.02
    if signals.get("verified_email") and signals.get("verified_phone"):
        bonus += 0.02

    # LinkedIn connected → 0.01
    if signals.get("linkedin_connected"):
        bonus += 0.01

    return min(bonus, 0.13)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def rank(
    job_description: str,
    retrieved: list,
    top_n: int = 100,
    progress_callback=None,
) -> list:
    """
    Scores and ranks retrieved candidates using a multi-signal composite.

    Args:
        job_description: Plain-text JD (used for skill extraction & experience heuristics).
        retrieved:       List of dicts from retrieve() — each must have
                         {"candidate_id", "raw_data", "semantic_score", "profile_text"}.
        top_n:           How many top candidates to return (default 100).
        progress_callback: Optional callable(str) for progress logging.

    Returns:
        List of top_n dicts, each augmented with:
            final_score     – composite score clamped to [0, 1]
            score_breakdown – dict of each sub-score component
    """
    if progress_callback:
        progress_callback("🧠 Extracting required skills from job description...")

    required_skills = _extract_required_skills(job_description)
    if progress_callback:
        progress_callback(
            f"  Found {len(required_skills)} skill keywords: "
            + (", ".join(required_skills[:10]) + ("…" if len(required_skills) > 10 else ""))
        )
        progress_callback(f"⚖️ Scoring {len(retrieved)} retrieved candidates...")

    scored = []
    for cand in retrieved:
        raw = cand.get("raw_data", {})
        signals = raw.get("redrob_signals", {})
        education = raw.get("education", [])

        # Sub-scores
        sem   = cand["semantic_score"]
        sk    = _skill_score(raw, required_skills)
        exp   = _experience_score(raw, job_description)
        beh   = _behavioral_score(signals)
        edu   = _education_score(education)

        # Weighted composite
        composite = (
            WEIGHTS["semantic"]    * sem
            + WEIGHTS["skills"]    * sk
            + WEIGHTS["experience"] * exp
            + WEIGHTS["behavioral"] * beh
            + WEIGHTS["education"]  * edu
        )

        # Availability multiplier
        avail = _availability_multiplier(signals)
        composite *= avail

        # Additive bonus
        bonus = _bonus_score(signals)
        final_score = min(composite + bonus, 1.0)

        scored.append(
            {
                **cand,
                "final_score": final_score,
                "score_breakdown": {
                    "semantic":     round(sem,   4),
                    "skills":       round(sk,    4),
                    "experience":   round(exp,   4),
                    "behavioral":   round(beh,   4),
                    "education":    round(edu,   4),
                    "availability": round(avail, 4),
                    "bonus":        round(bonus, 4),
                },
            }
        )

    # Primary sort: score descending; tie-break: candidate_id ascending (per challenge rules)
    scored.sort(key=lambda x: (-round(x["final_score"], 4), x["candidate_id"]))

    if progress_callback:
        top = scored[0]
        progress_callback(
            f"✅ Ranking done. Best candidate: {top['candidate_id']} "
            f"(score={top['final_score']:.4f})"
        )

    # Return min(top_n, len(scored)) to handle small pools gracefully
    return scored[:min(top_n, len(scored))]
