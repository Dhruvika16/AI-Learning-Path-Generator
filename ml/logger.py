"""
Real question-response logging
-------------------------------
Replaces "we only ever have synthetic training data" with an actual, growing
record of real quiz attempts -- captured locally, with zero external
services and zero API keys.

Every time a learner finishes a quiz (POST /result), app.py calls
`log_attempt(...)` with the per-question results plus the section tallies.
Each call appends ONE line of JSON to a local file:

    data/quiz_logs.jsonl

Why JSONL (one JSON object per line) instead of a database:
- No extra dependency, no server, nothing to configure.
- Append-only, so concurrent writes from Flask's dev server can't corrupt
  earlier rows the way an interrupted rewrite of a single big JSON/CSV file
  could.
- Trivial to read back with one line per call to `json.loads`.

This file never talks to the network and never reads/writes any secret or
API key -- it's pure local disk I/O.
"""

import json
import os
import time
from pathlib import Path

# data/quiz_logs.jsonl, sitting next to app.py regardless of current working dir
LOG_DIR = Path(__file__).resolve().parent.parent / "data_store"
LOG_PATH = LOG_DIR / "quiz_logs.jsonl"

# Below this many *real* logged attempts, the ML models fall back to the
# synthetic bootstrap dataset (see ml/skill_level_model.py /
# ml/roadmap_recommender.py). A RandomForest trained on a handful of rows
# would just memorize noise, so this floor keeps predictions sane while
# real data is still trickling in.
MIN_REAL_SAMPLES_FOR_TRAINING = 200


def log_attempt(skill, beginner_score, intermediate_score, advanced_score,
                 predicted_level, proficiency_score, question_results=None):
    """
    Append one real quiz attempt to the local log file.

    question_results: optional list of
        {"question": str, "difficulty": "Beginner"|"Intermediate"|"Advanced",
         "correct": bool}
    kept for future, more granular retraining (e.g. per-question difficulty
    calibration); not required by the current section-tally-based models.
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    record = {
        "ts": time.time(),
        "skill": skill,
        "beginner_score": beginner_score,
        "intermediate_score": intermediate_score,
        "advanced_score": advanced_score,
        "predicted_level": predicted_level,
        "proficiency_score": proficiency_score,
        "question_results": question_results or [],
    }

    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
    except OSError:
        # Logging real data is a nice-to-have, not something that should
        # ever crash a learner's quiz submission. Silently skip on disk
        # errors (e.g. read-only filesystem on some hosting tiers).
        pass


def load_attempts():
    """Read back every logged real attempt as a list of dicts. Returns []
    if the log doesn't exist yet (e.g. brand-new install, nobody has taken
    a quiz)."""
    if not LOG_PATH.exists():
        return []

    attempts = []
    with open(LOG_PATH, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                attempts.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # skip a corrupted line rather than failing the whole load
    return attempts


def real_data_ready_for_training():
    """True once enough real attempts have accumulated to be worth training
    on instead of (or blended with) the synthetic bootstrap set."""
    return len(load_attempts()) >= MIN_REAL_SAMPLES_FOR_TRAINING
