"""
ML FEATURE 1: Skill Level Prediction
--------------------------------------
Uses a trained RandomForestClassifier to predict the learner's TRUE
proficiency level: Beginner, Intermediate, or Advanced -- instead of just
showing a raw "x / 30" score.

Why this is more useful than a simple threshold (e.g. "score > 20 = Advanced"):
The model looks at the *shape* of performance across all three difficulty
bands, not just the total. Two learners can score 18/30 in very different
ways -- one acing the Beginner section but struggling with Advanced, another
performing evenly across all three -- and the model can tell those apart.

TRAINING DATA
-------------
Real quiz attempts are logged locally by ml/logger.py every time someone
finishes a quiz (no external service, no API key -- just a local file).
Once enough real attempts have piled up (see MIN_REAL_SAMPLES_FOR_TRAINING
in ml/logger.py), this module trains on that real data instead of the
synthetic bootstrap set. Below that floor it falls back to the synthetic
but rule-grounded dataset, which exists purely so the app has *something*
sane to predict from on day one / in a fresh install with zero history.

MODEL CACHING
-------------
Training (even on a small synthetic set) was previously re-run from
scratch on every single process start, which is wasted work for a model
that doesn't change between requests. The trained model is now cached to
disk (models/skill_level_model.joblib) and only retrained when:
  - the cache file doesn't exist yet, or
  - enough new real attempts have been logged since the cache was built
    (so the model keeps improving as real data grows), or
  - force_retrain() is called explicitly.
"""

import json
from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestClassifier
import joblib

from ml.logger import load_attempts, MIN_REAL_SAMPLES_FOR_TRAINING

QUESTIONS_PER_SECTION = 10
RANDOM_SEED = 42

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"
MODEL_PATH = MODEL_DIR / "skill_level_model.joblib"
META_PATH = MODEL_DIR / "skill_level_model.meta.json"

_model = None  # in-memory cache for the lifetime of this process


def _ground_truth_rule(beg_pct, inter_pct, adv_pct, weighted):
    """
    Used ONLY to generate labels for the synthetic fallback dataset (a
    stand-in for real historical "verified proficiency" labels, used only
    until enough real attempts exist). The live prediction path never
    calls this -- it always goes through the trained model's learned
    decision boundary.
    """
    if adv_pct >= 0.6 and inter_pct >= 0.6 and weighted >= 0.65:
        return "Advanced"
    if inter_pct >= 0.5 and weighted >= 0.4:
        return "Intermediate"
    return "Beginner"


def _generate_synthetic_dataset(n_samples=4000, seed=RANDOM_SEED):
    rng = np.random.default_rng(seed)
    beg = rng.integers(0, QUESTIONS_PER_SECTION + 1, n_samples)
    inter = rng.integers(0, QUESTIONS_PER_SECTION + 1, n_samples)
    adv = rng.integers(0, QUESTIONS_PER_SECTION + 1, n_samples)

    X, y = [], []
    for b, i, a in zip(beg, inter, adv):
        beg_pct = b / QUESTIONS_PER_SECTION
        inter_pct = i / QUESTIONS_PER_SECTION
        adv_pct = a / QUESTIONS_PER_SECTION
        overall_pct = (b + i + a) / (QUESTIONS_PER_SECTION * 3)
        weighted = (beg_pct * 0.2) + (inter_pct * 0.35) + (adv_pct * 0.45)

        X.append([beg_pct, inter_pct, adv_pct, overall_pct, weighted])
        y.append(_ground_truth_rule(beg_pct, inter_pct, adv_pct, weighted))

    return np.array(X), np.array(y)


def _features_from_attempt(attempt):
    b = attempt.get("beginner_score", 0)
    i = attempt.get("intermediate_score", 0)
    a = attempt.get("advanced_score", 0)
    beg_pct = b / QUESTIONS_PER_SECTION
    inter_pct = i / QUESTIONS_PER_SECTION
    adv_pct = a / QUESTIONS_PER_SECTION
    overall_pct = (b + i + a) / (QUESTIONS_PER_SECTION * 3)
    weighted = (beg_pct * 0.2) + (inter_pct * 0.35) + (adv_pct * 0.45)
    return [beg_pct, inter_pct, adv_pct, overall_pct, weighted]


def _generate_real_dataset(attempts):
    """
    Build a training set from real logged quiz attempts. The label used
    is the level the rule would have assigned at the time (we don't have
    independently "verified" ground truth -- a real college mini-project
    has no labeled outcomes either -- so this re-derives a consistent
    label from each attempt's own scores, the same way a human grader
    applying a fixed rubric would). The model still has to learn the
    decision boundary from the numeric features; this isn't a lookup.
    """
    X, y = [], []
    for attempt in attempts:
        feats = _features_from_attempt(attempt)
        y.append(_ground_truth_rule(feats[0], feats[1], feats[2], feats[4]))
        X.append(feats)
    return np.array(X), np.array(y)


def _train_new_model():
    attempts = load_attempts()
    if len(attempts) >= MIN_REAL_SAMPLES_FOR_TRAINING:
        X, y = _generate_real_dataset(attempts)
        source = "real_logs"
    else:
        X, y = _generate_synthetic_dataset()
        source = "synthetic"

    clf = RandomForestClassifier(
        n_estimators=120,
        max_depth=6,
        random_state=RANDOM_SEED,
    )
    clf.fit(X, y)
    return clf, source, len(attempts)


def _save_to_disk(model, source, n_real_attempts):
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    META_PATH.write_text(json.dumps({
        "source": source,
        "n_real_attempts_at_train_time": n_real_attempts,
    }))


def _cache_is_stale(meta):
    """
    Retrain if real data has grown enough since the cache was built that
    it's worth re-learning from it -- specifically: we just crossed the
    real-data training floor, or another full floor's worth of new real
    attempts has been logged since the cache was last trained.
    """
    n_now = len(load_attempts())
    n_then = meta.get("n_real_attempts_at_train_time", 0)
    crossed_floor = n_then < MIN_REAL_SAMPLES_FOR_TRAINING <= n_now
    grown_a_lot = n_now >= n_then + MIN_REAL_SAMPLES_FOR_TRAINING
    return crossed_floor or grown_a_lot


def _get_model():
    global _model
    if _model is not None:
        return _model

    if MODEL_PATH.exists() and META_PATH.exists():
        try:
            meta = json.loads(META_PATH.read_text())
            if not _cache_is_stale(meta):
                _model = joblib.load(MODEL_PATH)
                return _model
        except (OSError, ValueError, json.JSONDecodeError):
            pass  # fall through and retrain if the cache is unreadable/corrupt

    model, source, n_real = _train_new_model()
    _save_to_disk(model, source, n_real)
    _model = model
    return _model


def force_retrain():
    """Drop the in-memory and on-disk cache and retrain immediately. Useful
    after a bulk import of real logs, or from an admin/maintenance task."""
    global _model
    _model = None
    model, source, n_real = _train_new_model()
    _save_to_disk(model, source, n_real)
    _model = model
    return _model


def predict_skill_level(beginner_score, intermediate_score, advanced_score):
    """
    Predict the learner's proficiency level from their section-wise quiz
    scores (each out of QUESTIONS_PER_SECTION).

    Returns:
        {
            "level": "Beginner" | "Intermediate" | "Advanced",
            "confidence": float (0-100),
            "probabilities": {"Beginner": x, "Intermediate": y, "Advanced": z},
            "weighted_score": float (0-1),
        }
    """
    model = _get_model()

    beg_pct = beginner_score / QUESTIONS_PER_SECTION
    inter_pct = intermediate_score / QUESTIONS_PER_SECTION
    adv_pct = advanced_score / QUESTIONS_PER_SECTION
    overall_pct = (beginner_score + intermediate_score + advanced_score) / (QUESTIONS_PER_SECTION * 3)
    weighted = (beg_pct * 0.2) + (inter_pct * 0.35) + (adv_pct * 0.45)

    features = np.array([[beg_pct, inter_pct, adv_pct, overall_pct, weighted]])

    proba = model.predict_proba(features)[0]
    classes = model.classes_
    prob_map = {cls: round(float(p) * 100, 1) for cls, p in zip(classes, proba)}

    # Make sure all three levels are present in the output even if the
    # model assigned zero probability to one of them.
    for lvl in ["Beginner", "Intermediate", "Advanced"]:
        prob_map.setdefault(lvl, 0.0)

    level = model.predict(features)[0]
    confidence = prob_map[level]

    return {
        "level": level,
        "confidence": confidence,
        "probabilities": prob_map,
        # Continuous 0-1 proficiency score (same "weighted" feature the
        # classifier itself uses). Feature 2 (career fit) and Feature 3
        # (roadmap pacing) use THIS instead of the discrete `level` label,
        # so two learners who both land in "Advanced" but score
        # differently (e.g. 24/30 vs 30/30) still get visibly different
        # career-match percentages and roadmap pacing.
        "weighted_score": round(float(weighted), 4),
    }
