"""
reasoning/__init__.py

Generates concise, one-line human-readable reasoning for each ranked candidate.
Uses a rule-based template approach — no LLM API calls required (offline-safe).

Output format (per challenge spec): short plain text, e.g.
  "ML Engineer with 5.2 yrs exp; skills: PyTorch, NLP, MLOps; response rate 78%; 30d notice."
"""

PROFICIENCY_ORDER = {"expert": 4, "advanced": 3, "intermediate": 2, "beginner": 1}
TIER_LABEL = {
    "tier_1": "tier-1 institution",
    "tier_2": "tier-2 institution",
    "tier_3": None,
    "tier_4": None,
    "unknown": None,
}


def _top_skills_text(raw_data: dict, n: int = 4) -> str:
    """Returns top-N skills sorted by proficiency desc, then endorsements desc."""
    skills = raw_data.get("skills", [])
    sorted_skills = sorted(
        skills,
        key=lambda s: (PROFICIENCY_ORDER.get(s.get("proficiency", "beginner"), 1), s.get("endorsements", 0)),
        reverse=True,
    )
    return ", ".join(s["name"] for s in sorted_skills[:n])


def _build_reasoning(candidate: dict) -> str:
    """Build a one-liner explanation for a single candidate."""
    raw = candidate.get("raw_data", {})
    profile = raw.get("profile", {})
    signals = raw.get("redrob_signals", {})
    education = raw.get("education", [])
    breakdown = candidate.get("score_breakdown", {})

    title = profile.get("current_title", "Professional")
    yoe = profile.get("years_of_experience", 0)
    location = profile.get("location", "")
    country = profile.get("country", "")

    top_skills = _top_skills_text(raw, n=4)
    response_rate = signals.get("recruiter_response_rate", 0.0)
    interview_rate = signals.get("interview_completion_rate", 0.0)
    notice = signals.get("notice_period_days", 90)
    open_to_work = signals.get("open_to_work_flag", False)
    github = signals.get("github_activity_score", -1.0)

    # Best education tier
    best_tier = None
    if education:
        best_tier_key = max(
            (edu.get("tier", "unknown") for edu in education),
            key=lambda t: {"tier_1": 4, "tier_2": 3, "tier_3": 2, "tier_4": 1, "unknown": 0}.get(t, 0),
        )
        best_tier = TIER_LABEL.get(best_tier_key)

    # Certifications count
    certs = raw.get("certifications", [])

    parts = []

    # Core identity
    parts.append(f"{title} with {yoe:.1f} yrs exp")

    # Skills
    if top_skills:
        parts.append(f"skills: {top_skills}")

    # Engagement
    if response_rate > 0:
        parts.append(f"recruiter response {response_rate:.0%}")

    # Availability
    if open_to_work:
        if notice == 0:
            parts.append("immediately available")
        elif notice <= 30:
            parts.append(f"open to work; {notice}d notice")
        else:
            parts.append(f"open to work; {notice}d notice")
    elif notice <= 30:
        parts.append(f"{notice}d notice")

    # Interview completion (only if notably high)
    if interview_rate >= 0.80:
        parts.append(f"interview rate {interview_rate:.0%}")

    # GitHub (only if meaningful)
    if github >= 30:
        parts.append(f"GitHub {github:.0f}/100")

    # Education
    if best_tier:
        parts.append(best_tier)

    # Certifications
    if len(certs) >= 2:
        parts.append(f"{len(certs)} certifications")

    reasoning = "; ".join(parts) + "."

    # Hard cap at 250 chars (CSV cell limit for readability)
    if len(reasoning) > 250:
        reasoning = reasoning[:247] + "..."

    return reasoning


def reason(
    job_description: str,
    ranked: list,
    progress_callback=None,
) -> list:
    """
    Adds a 'reasoning' string to each candidate dict.

    Args:
        job_description: Not used in the rule-based approach but kept for API compatibility
                         (could be used by an LLM-based reasoner in the future).
        ranked:          List of scored candidate dicts from rank().
        progress_callback: Optional callable(str) for progress logging.

    Returns:
        Same list, each dict augmented with a "reasoning" key.
    """
    if progress_callback:
        progress_callback(f"💬 Generating reasoning for {len(ranked)} candidates...")

    result = []
    for cand in ranked:
        result.append(
            {
                **cand,
                "reasoning": _build_reasoning(cand),
            }
        )

    if progress_callback:
        progress_callback("✅ Reasoning generated.")

    return result
