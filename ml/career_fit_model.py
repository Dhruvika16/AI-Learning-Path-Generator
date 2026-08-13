"""
ML FEATURE 2: Career Fit Scoring
------------------------------------
Ranks every career in `career_data` by how well it fits the learner, based
on the single skill they were quizzed on and how well they actually scored
on that quiz. This ties directly into the existing roadmap feature --
instead of the learner having to pick a career goal blindly up front, they
get a data-driven suggestion of which careers their tested skill (and how
well they know it) actually supports.

Approach: content-based recommendation using cosine similarity over
skill-presence vectors (scikit-learn's cosine_similarity). Each career is
represented as a binary vector over the full skill catalogue (1 if that
skill is required for the career, 0 otherwise). The learner is represented
the same way, except their tested skill's entry is weighted by their
*continuous* assessment score instead of a flat 1.

IMPORTANT: the weight is driven by `proficiency_score` (a 0-1 float coming
straight from the skill-level model's underlying weighted quiz score), NOT
by the 3-bucket `predicted_level` label. Using only the discrete label
meant two learners landing in the same bucket (e.g. both "Advanced", one
scoring 24/30 and the other 30/30) got an identical, "frozen" career-match
percentage that never moved unless the bucket itself changed -- this is
the bug where the career list on the results page looked like it "wasn't
updating" with the score. Feeding in the continuous score instead means
the match percentages shift smoothly with every point gained or lost on
the quiz, while `predicted_level` is still returned/used only for display
and for the explicit-match boost.
"""

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Floor/ceiling for the demonstrated-skill weight. A 0% scorer still gets
# some credit for having attempted the skill at all (0.3); a perfect
# scorer gets full credit (1.0). Everything in between scales linearly
# with the learner's actual quiz performance.
MIN_SKILL_WEIGHT = 0.3
MAX_SKILL_WEIGHT = 1.0

# Additive boost when the tested skill is explicitly part of a career's
# required-skill list (on top of the cosine similarity score). The boost
# itself also scales (lightly) with proficiency_score, so even careers
# that already contain the tested skill keep responding to score changes.
EXPLICIT_MATCH_BOOST = 0.15


def _build_skill_index(all_skills, tested_skill):
    skill_index = {s: i for i, s in enumerate(all_skills)}
    if tested_skill not in skill_index:
        skill_index[tested_skill] = len(skill_index)
    return skill_index


def _vector_for_skills(required_skills, skill_index):
    vec = np.zeros(len(skill_index))
    for s in required_skills:
        if s in skill_index:
            vec[skill_index[s]] = 1.0
    return vec


def _vector_for_user(tested_skill, proficiency_score, skill_index):
    vec = np.zeros(len(skill_index))
    if tested_skill in skill_index:
        weight = MIN_SKILL_WEIGHT + (MAX_SKILL_WEIGHT - MIN_SKILL_WEIGHT) * proficiency_score
        vec[skill_index[tested_skill]] = weight
    return vec


def score_careers(tested_skill, proficiency_score, career_data, all_skills,
                   predicted_level=None, top_n=5):
    """
    Returns the top_n careers sorted by descending fit score:
        [{"career": str, "match_pct": float, "skill_in_path": bool,
          "required_skills": [str, ...]}, ...]

    `proficiency_score` is a 0-1 float (the learner's continuous quiz
    performance) and is what actually drives the match percentages.
    `predicted_level` is optional and only kept for backward
    compatibility / display -- it no longer affects the score.
    """
    proficiency_score = float(np.clip(proficiency_score, 0.0, 1.0))

    skill_index = _build_skill_index(all_skills, tested_skill)
    user_vec = _vector_for_user(tested_skill, proficiency_score, skill_index).reshape(1, -1)

    results = []
    for career, info in career_data.items():
        required = info.get("required_skills", [])
        career_vec = _vector_for_skills(required, skill_index).reshape(1, -1)

        sim = float(cosine_similarity(user_vec, career_vec)[0][0])
        skill_in_path = tested_skill in required
        boost = EXPLICIT_MATCH_BOOST * (0.5 + 0.5 * proficiency_score) if skill_in_path else 0.0

        final_score = min(1.0, sim + boost)

        results.append({
            "career": career,
            "match_pct": round(final_score * 100, 1),
            "skill_in_path": skill_in_path,
            "required_skills": required,
        })

    results.sort(key=lambda r: r["match_pct"], reverse=True)
    return results[:top_n]
