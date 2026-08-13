"""
ML FEATURE 3: Personalized Roadmap Recommendations
-----------------------------------------------------
Reorders and paces a learner's skill-gap roadmap using a trained
RandomForestRegressor instead of a fixed list-position slice
(roadmap[:2], roadmap[2:4], roadmap[4:], as the project did before).

The model predicts a "learn-this-now" priority score for every missing
skill, based on:
    - how difficult the skill typically is
    - the learner's continuous quiz-performance score (0-1), NOT a
      3-bucket label -- see note below
    - where the skill sits in the career's required-skill list

Beginners (low score) get an easy-first ordering with smaller weekly
chunks (more runway), while strong scorers get a harder-first, more
compressed plan since their fundamentals are likely already in place.
This is what makes the recommendation "personalized" -- the same
missing-skill list produces a different roadmap order and pace
depending on the learner.

WHY CONTINUOUS, NOT 3 FIXED BUCKETS:
Earlier this only keyed off `predicted_level` (Beginner/Intermediate/
Advanced), so every learner who landed in the same bucket got the exact
same chunk size and ordering -- effectively a "fixed" plan regardless of
how they actually scored within that bucket. Everything below now takes
`proficiency_score`, the learner's actual 0-1 quiz score, so the pacing
scales smoothly with real performance instead of snapping between 3
hard-coded settings.

TRAINING DATA & MODEL CACHING
------------------------------
There's no notion of a logged "correct" skill ordering the way there is
a logged quiz score, so this regressor keeps training on the synthetic,
rule-grounded priority dataset described below -- but it no longer
retrains on every process start. The fitted model is cached to disk
(models/roadmap_recommender.joblib) and loaded from there on subsequent
runs; delete that file (or call force_retrain()) to force a rebuild, e.g.
after changing _DIFFICULTY or the synthetic generation logic.
"""

from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestRegressor
import joblib

RANDOM_SEED = 42

MODEL_DIR = Path(__file__).resolve().parent.parent / "models"
MODEL_PATH = MODEL_DIR / "roadmap_recommender.joblib"

# Rough mapping used only when a caller hands us a discrete level label
# instead of a numeric score (kept for backward compatibility).
_LEVEL_TO_SCORE = {"Beginner": 0.25, "Intermediate": 0.55, "Advanced": 0.85}

# Approximate difficulty rating (1 = easy/foundational, 3 = advanced/hard)
# for skills that appear across the career catalogue. Any skill not
# listed here defaults to medium difficulty (2).
_DIFFICULTY = {
    "HTML": 1, "CSS": 1, "Git": 1, "Linux": 1, "Excel": 1,
    "OOP Concepts": 1, "Data Cleaning": 1, "Wireframing": 1,
    "User Research": 1, "Design Principles": 1, "Figma": 1,

    "Java": 2, "C": 2, "C++": 2, "JavaScript": 2, "Data Structures": 2,
    "Algorithms": 2, "React": 2, "Node.js": 2, "MySQL": 2, "MongoDB": 2,
    "Docker": 2, "AWS": 2, "Statistics": 2, "Data Visualization": 2,
    "SQL": 2, "Power BI": 2, "Tableau": 2, "Firebase": 2, "CI/CD": 2,
    "Python": 2, "REST APIs": 2, "Database": 2, "Deployment": 2,
    "Game Physics": 2, "Graphics": 2, "Unity": 2, "Hadoop": 2,
    "Blockchain Basics": 2,

    "Machine Learning": 3, "Deep Learning": 3, "Neural Networks": 3,
    "NLP": 3, "Computer Vision": 3, "Kubernetes": 3, "Cryptography": 3,
    "Spark": 3, "Probability": 3, "Linear Algebra": 3, "Solidity": 3,
    "Math": 3,
}

_model = None  # in-memory cache for the lifetime of this process


def _coerce_proficiency_score(proficiency_score, predicted_level):
    """Accept either a 0-1 numeric score, a discrete level label, or
    nothing at all, and always return a usable 0-1 float."""
    if proficiency_score is not None:
        try:
            return float(np.clip(float(proficiency_score), 0.0, 1.0))
        except (TypeError, ValueError):
            pass
    if predicted_level:
        return _LEVEL_TO_SCORE.get(predicted_level, 0.5)
    return 0.5


def _chunk_size(proficiency_score):
    """
    Continuous weekly pace: a 0% scorer gets 2 skills/week (gentle
    ramp-up), a 100% scorer gets 5 skills/week (compressed, since
    fundamentals are presumably already solid). Every score in between
    gets its own proportional chunk size instead of snapping between 3
    fixed values.
    """
    return int(round(np.clip(2 + proficiency_score * 3, 2, 5)))


def _difficulty_norm(skill):
    return _DIFFICULTY.get(skill, 2) / 3.0


def _ground_truth_priority(difficulty_norm, score, position_ratio, noise=0.0):
    """
    Used ONLY to label the synthetic training set:
      - Low scorers: prioritise easy skills and skills that appear earlier
        in the required-skill list (foundations first).
      - High scorers: prioritise harder / more differentiating skills
        sooner, since fundamentals are likely already covered.
      - Mid-range: a smooth blend of the two behaviours.
    The live prediction path never calls this directly -- it always goes
    through the trained model.
    """
    priority = (
        score * (difficulty_norm * 0.6 + (1 - position_ratio) * 0.4)
        + (1 - score) * ((1 - difficulty_norm) * 0.7 + (1 - position_ratio) * 0.3)
    )
    return float(np.clip(priority + noise, 0.0, 1.0))


def _generate_synthetic_dataset(n_samples=3000, seed=RANDOM_SEED):
    rng = np.random.default_rng(seed)
    difficulty_norm = rng.integers(1, 4, n_samples) / 3.0
    score = rng.random(n_samples)  # continuous 0-1, not 3 discrete buckets
    position_ratio = rng.random(n_samples)
    noise = rng.normal(0, 0.05, n_samples)

    X = np.column_stack([difficulty_norm, score, position_ratio])
    y = np.array([
        _ground_truth_priority(d, s, p, n)
        for d, s, p, n in zip(difficulty_norm, score, position_ratio, noise)
    ])
    return X, y


def _train_new_model():
    X, y = _generate_synthetic_dataset()
    reg = RandomForestRegressor(
        n_estimators=120,
        max_depth=6,
        random_state=RANDOM_SEED,
    )
    reg.fit(X, y)
    return reg


def _save_to_disk(model):
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)


def _get_model():
    global _model
    if _model is not None:
        return _model

    if MODEL_PATH.exists():
        try:
            _model = joblib.load(MODEL_PATH)
            return _model
        except (OSError, ValueError, EOFError):
            pass  # fall through and retrain if the cache file is unreadable/corrupt

    model = _train_new_model()
    _save_to_disk(model)
    _model = model
    return _model


def force_retrain():
    """Drop the in-memory and on-disk cache and retrain immediately. Useful
    after changing _DIFFICULTY or the synthetic generation logic."""
    global _model
    _model = None
    model = _train_new_model()
    _save_to_disk(model)
    _model = model
    return _model


def _rank_skills(missing_skills, proficiency_score):
    """Returns missing_skills reordered by predicted learn-priority (desc)."""
    if not missing_skills:
        return []

    model = _get_model()
    n = len(missing_skills)

    features = np.array([
        [_difficulty_norm(skill), proficiency_score, i / max(n - 1, 1)]
        for i, skill in enumerate(missing_skills)
    ])

    priorities = model.predict(features)
    ranked = sorted(
        zip(missing_skills, priorities),
        key=lambda pair: pair[1],
        reverse=True,
    )
    return [skill for skill, _ in ranked]


def build_personalized_target_roadmap(missing_skills, proficiency_score=None, predicted_level=None):
    """
    Replaces the old static [:2] / [2:4] / [4:] slice with an ML-ranked,
    score-aware ordering, still bucketed into foundation/intermediate/
    advanced tiers so the existing roadmap UI keeps working unchanged.
    """
    score = _coerce_proficiency_score(proficiency_score, predicted_level)
    ranked = _rank_skills(missing_skills, score)
    chunk = _chunk_size(score)

    return {
        "foundation": ranked[:chunk],
        "intermediate": ranked[chunk:chunk * 2],
        "advanced": ranked[chunk * 2:],
    }


def build_weekly_plan(target_roadmap, proficiency_score=None, predicted_level=None):
    """
    Builds a week-by-week plan whose pacing (skills bundled per week, and
    the suggested daily study split) scales continuously with the
    learner's actual score -- low scorers get smaller, more frequent
    chunks and a gentler lab:theory ratio; high scorers get a compressed,
    faster plan with more hands-on lab time. Returns:
        {"Week 1": {"tasks": [...], "theory_hours": float,
                     "lab_minutes": int}, ...}
    """
    score = _coerce_proficiency_score(proficiency_score, predicted_level)
    chunk = _chunk_size(score)
    all_skills_ranked = (
        target_roadmap.get("foundation", [])
        + target_roadmap.get("intermediate", [])
        + target_roadmap.get("advanced", [])
    )

    plan = {}
    week_num = 1
    for i in range(0, len(all_skills_ranked), chunk):
        week_skills = all_skills_ranked[i:i + chunk]
        # More skills packed into a week -> a bit more daily theory time.
        # Higher demonstrated proficiency -> more hands-on lab time and
        # slightly less raw theory, since fundamentals need less repeating.
        theory_hours = round(1.0 + 0.4 * len(week_skills) - 0.3 * score, 1)
        lab_minutes = int(round(60 + 60 * score))
        plan[f"Week {week_num}"] = {
            "tasks": week_skills,
            "theory_hours": max(0.5, theory_hours),
            "lab_minutes": lab_minutes,
        }
        week_num += 1

    plan[f"Week {week_num}"] = {
        "tasks": ["Final Capstone Project & Portfolio Building"],
        "theory_hours": 0.5,
        "lab_minutes": int(round(120 + 60 * score)),
    }
    return plan
