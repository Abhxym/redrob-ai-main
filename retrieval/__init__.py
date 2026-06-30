"""
retrieval/__init__.py

Semantic search over candidate profiles using sentence-transformers + FAISS.
Narrows 5,000 candidates down to the top-K most relevant for a given job description.

Embedding cache is stored to disk so the expensive encoding step only runs once.
"""

import json
import numpy as np
from pathlib import Path

PROFILES_PATH = Path("data/candidate_profiles.json")
EMBEDDINGS_CACHE_PATH = Path("data/embeddings_cache.npy")
IDS_CACHE_PATH = Path("data/candidate_ids_cache.json")

MODEL_NAME = "all-MiniLM-L6-v2"  # ~80 MB, fast on CPU, strong semantic quality

_model = None  # Singleton — loaded once per process


def _get_model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(MODEL_NAME)
    return _model


def _load_profiles():
    with open(PROFILES_PATH, encoding="utf-8") as f:
        return json.load(f)


def _build_or_load_embeddings(profile_texts: list, profile_ids: list, progress_callback=None):
    """Returns float32 numpy array of shape (N, D). Uses on-disk cache when valid."""
    import faiss  # noqa

    if EMBEDDINGS_CACHE_PATH.exists() and IDS_CACHE_PATH.exists():
        with open(IDS_CACHE_PATH, encoding="utf-8") as f:
            cached_ids = json.load(f)
        if cached_ids == profile_ids:
            if progress_callback:
                progress_callback("✅ Loading cached embeddings from disk...")
            return np.load(str(EMBEDDINGS_CACHE_PATH)).astype("float32")
        else:
            if progress_callback:
                progress_callback("⚠️ Embedding cache is stale — rebuilding...")

    if progress_callback:
        progress_callback(
            f"⏳ Encoding {len(profile_texts)} profiles with '{MODEL_NAME}' "
            f"(first run only — ~2-4 min on CPU)..."
        )

    model = _get_model()
    embeddings = model.encode(
        profile_texts,
        batch_size=64,
        show_progress_bar=True,
        normalize_embeddings=True,
    ).astype("float32")

    EMBEDDINGS_CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    np.save(str(EMBEDDINGS_CACHE_PATH), embeddings)
    with open(str(IDS_CACHE_PATH), "w", encoding="utf-8") as f:
        json.dump(profile_ids, f)

    if progress_callback:
        progress_callback("✅ Embeddings built and cached to disk.")

    return embeddings


def retrieve(
    job_description: str,
    candidates: list,
    top_k: int = 300,
    progress_callback=None,
) -> list:
    """
    Semantic search: returns the top_k candidates most similar to the job description.

    Args:
        job_description: Plain-text job description.
        candidates:      Raw list of candidate dicts from sample_candidates.json.
        top_k:           Number of candidates to return (recommend 200-400 for a pool of 5000).
        progress_callback: Optional callable(str) for logging progress.

    Returns:
        List of dicts, each containing:
            candidate_id    – "CAND_XXXXXXX"
            profile_text    – pre-processed text document used for embedding
            raw_data        – original candidate dict
            semantic_score  – cosine similarity score (0-1, higher = better match)
    """
    import faiss

    if progress_callback:
        progress_callback("📂 Loading candidate profiles...")

    profiles = _load_profiles()
    profile_texts = [p["profile_text"] for p in profiles]
    profile_ids = [p["candidate_id"] for p in profiles]

    # Build a fast lookup from candidate_id → raw candidate dict
    raw_map = {c["candidate_id"]: c for c in candidates}

    # --- Corpus embeddings (cached) ---
    corpus_embeddings = _build_or_load_embeddings(profile_texts, profile_ids, progress_callback)

    # Ensure L2-normalized (required for inner-product = cosine)
    faiss.normalize_L2(corpus_embeddings)

    # --- Embed the job description ---
    if progress_callback:
        progress_callback("🔍 Embedding job description...")

    model = _get_model()
    jd_embedding = model.encode(
        [job_description],
        normalize_embeddings=True,
    ).astype("float32")
    faiss.normalize_L2(jd_embedding)

    # --- FAISS flat index (exact search, suitable for 5K vectors) ---
    dim = corpus_embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(corpus_embeddings)

    actual_k = min(top_k, len(profiles))
    scores, indices = index.search(jd_embedding, actual_k)

    retrieved = []
    for score, idx in zip(scores[0], indices[0]):
        cid = profile_ids[idx]
        retrieved.append(
            {
                "candidate_id": cid,
                "profile_text": profile_texts[idx],
                "raw_data": raw_map.get(cid, {}),
                "semantic_score": float(score),
            }
        )

    if progress_callback:
        progress_callback(
            f"✅ Retrieved top {len(retrieved)} candidates "
            f"(best score: {retrieved[0]['semantic_score']:.4f})"
        )

    return retrieved
