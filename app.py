import os
import random
from urllib.parse import quote_plus
from flask import Flask, render_template, request
from data import (
    career_data,
    all_skills,
    all_domains,
    beginner_questions,
    intermediate_questions,
    advanced_questions,
    skill_specific_questions,
)
from ml.skill_level_model import predict_skill_level
from ml.career_fit_model import score_careers
from ml.roadmap_recommender import build_personalized_target_roadmap, build_weekly_plan
from ml.logger import log_attempt

app = Flask(__name__)

# ------------------ PRODUCTION CONFIG ------------------
# SECRET_KEY signs Flask's session cookies / CSRF tokens. It's NOT a
# third-party API key -- nothing external is called with it, it's just a
# random string Flask uses internally. In production, set the SECRET_KEY
# environment variable (e.g. on Render/Railway/Heroku's dashboard) to a
# random value such as the output of:
#     python -c "import secrets; print(secrets.token_hex(32))"
# Locally, the hard-coded fallback below is used so `python app.py` keeps
# working with zero setup. Never reuse the fallback value in production.
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-only-fallback-key-change-me"
)

# Debug mode (auto-reload + interactive debugger) must be OFF in
# production -- it can leak source code and allow arbitrary code
# execution through the in-browser debugger if ever exposed publicly.
# Controlled by an env var so hosting platforms can leave it unset
# (defaults to off) while local dev can opt in with FLASK_DEBUG=1.
DEBUG_MODE = os.environ.get("FLASK_DEBUG", "0") == "1"

QUESTIONS_PER_SECTION = 10

# ------------------ ROADMAP LOGIC ------------------

def _split_proportional(items):
    """
    Splits a list into 3 tiers (foundation/intermediate/advanced) sized
    proportionally to how many items there are, instead of the old
    hard-coded [:2] / [2:4] / [4:] cut -- so someone who already knows 1
    skill and someone who knows 9 both get a sensible, non-fixed split.
    """
    n = len(items)
    if n == 0:
        return [], [], []
    third = max(1, round(n / 3))
    return items[:third], items[third:third * 2], items[third * 2:]


def generate_roadmap(user_skills, goal, predicted_level=None, proficiency_score=None):
    goal = goal.strip()
    for key in career_data.keys():
        if key.lower() == goal.lower():
            goal = key
            break

    data = career_data.get(goal)
    if not data:
        return {"foundation":[], "intermediate":[], "advanced":[]}, \
               {"foundation":[], "intermediate":[], "advanced":[]}, {}

    raw_courses = data.get("courses", {})
    required = data.get("required_skills", [])

    # Build one curriculum module per required skill for this career, not
    # just the handful that happen to have a curated entry in data.py's
    # "courses" dict. Careers like "Game Developer" or "Cloud Engineer"
    # only had 1 curated course out of 4-5 required skills, which made the
    # Detailed Curriculum tab look empty/incomplete. Curated titles are
    # still used as the resource search term when available; any required
    # skill without a curated title falls back to a sensible default
    # ("<Skill> Tutorial") so every skill gets a real module.
    enriched_courses = {}
    for skill in required:
        resource = raw_courses.get(skill, skill)

        # Fix for "Not Found" error: ensures link is always a valid URL
        if isinstance(resource, str) and not resource.startswith("http"):
            link = f"https://www.google.com/search?q={quote_plus(resource + ' tutorial')}"
        else:
            link = resource

        # Dynamically create YouTube search links for ANY skill
        enriched_courses[skill] = {
            "resource": link,
            "youtube": [
                {"name": "FreeCodeCamp", "url": f"https://www.youtube.com/results?search_query={quote_plus(skill + ' course freecodecamp')}"},
                {"name": "Programming with Mosh", "url": f"https://www.youtube.com/results?search_query={quote_plus(skill + ' tutorial mosh')}"},
                {"name": "Edureka", "url": f"https://www.youtube.com/results?search_query={quote_plus(skill + ' full course edureka')}"}
            ]
        }

    known = [s for s in required if s in user_skills]
    missing = [s for s in required if s not in user_skills]

    foundation, intermediate, advanced = _split_proportional(known)
    known_roadmap = {"foundation": foundation, "intermediate": intermediate, "advanced": advanced}

    # ---------- ML FEATURE 3: Personalized Roadmap Recommendations ----------
    # Uses the learner's continuous quiz score (proficiency_score) to
    # ML-rank and re-pace the missing skills instead of just slicing the
    # list in its original order. Falls back to predicted_level (and then
    # a plain proportional split) only if neither is available.
    if proficiency_score is not None or predicted_level:
        target_roadmap = build_personalized_target_roadmap(
            missing, proficiency_score=proficiency_score, predicted_level=predicted_level
        )
    else:
        f, i, a = _split_proportional(missing)
        target_roadmap = {"foundation": f, "intermediate": i, "advanced": a}

    return known_roadmap, target_roadmap, enriched_courses
# ------------------ WEEKLY PLAN ------------------

def generate_weekly_plan(roadmap, predicted_level=None, proficiency_score=None):
    # ML FEATURE 3: when we know the learner's quiz score, use the
    # ML-paced weekly plan (chunk size + daily hours adapt continuously to
    # the score) instead of a fixed Week1/2/3 split.
    if proficiency_score is not None or predicted_level:
        return build_weekly_plan(roadmap, proficiency_score=proficiency_score, predicted_level=predicted_level)

    foundation = roadmap.get("foundation") or []
    intermediate = roadmap.get("intermediate") or []
    advanced = roadmap.get("advanced") or []

    plan = {}
    week_num = 1
    for tasks in (foundation, intermediate, advanced):
        if tasks:
            plan[f"Week {week_num}"] = {"tasks": tasks, "theory_hours": 1.5, "lab_minutes": 90}
            week_num += 1

    plan[f"Week {week_num}"] = {
        "tasks": ["Final Capstone Project & Portfolio Building"],
        "theory_hours": 0.5,
        "lab_minutes": 150,
    }
    return plan

# ------------------ QUIZ GENERATION ------------------

def _build_section(question_pool, skill, count=QUESTIONS_PER_SECTION):
    # random.sample picks `count` DIFFERENT questions out of the pool
    # with no repeats in this draw. Because it's called fresh on every
    # request, you get a new random combination of 10 questions each
    # time the quiz is generated (not the same 10 reshuffled).
    chosen = random.sample(question_pool, count)
    return [
        {
            "question": q["question"].replace("{skill}", skill),
            "options": q["options"],
            "answer": q["answer"]
        }
        for q in chosen
    ]

def generate_quiz_for_skill(skill):
    # Use real skill-specific questions for top skills; fall back to generic templates
    if skill in skill_specific_questions:
        specific = skill_specific_questions[skill]
        return {
            "Beginner":     random.sample(specific["Beginner"],     min(QUESTIONS_PER_SECTION, len(specific["Beginner"]))),
            "Intermediate": random.sample(specific["Intermediate"], min(QUESTIONS_PER_SECTION, len(specific["Intermediate"]))),
            "Advanced":     random.sample(specific["Advanced"],     min(QUESTIONS_PER_SECTION, len(specific["Advanced"]))),
        }
    return {
        "Beginner": _build_section(beginner_questions, skill),
        "Intermediate": _build_section(intermediate_questions, skill),
        "Advanced": _build_section(advanced_questions, skill),
    }
# ------------------ HOME ------------------

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        name = request.form.get("name")
        goal = request.form.get("goal")
        skills = request.form.get("skills")

        # Validation
        if not name or not goal or not skills:
            return render_template(
                "index.html",
                domains=all_domains,
                skills_list=all_skills,
                error="Please fill in all fields!"
            )

        # ✅ Generate a 30-question quiz (10 Beginner + 10 Intermediate + 10 Advanced)
        # for the selected skill. Random each time -> see generate_quiz_for_skill above.
        quiz = generate_quiz_for_skill(skills)

        return render_template(
            "quiz.html",
            name=name,
            goal=goal,
            skills=skills,
            quiz=quiz
        )

    return render_template(
        "index.html",
        domains=all_domains,
        skills_list=all_skills
    )

# ------------------ RESULT (QUIZ SCORE + ML PREDICTIONS) ------------------

@app.route("/result", methods=["POST"])
def result():

    score = 0
    total = 0

    # Section-wise tallies, used as input features for the ML skill-level
    # model. Questions are submitted as q0..q29 where qid 0-9 = Beginner,
    # 10-19 = Intermediate, 20-29 = Advanced (see quiz.html's qid namespace).
    beginner_score = 0
    intermediate_score = 0
    advanced_score = 0

    for key in request.form:
        if key.startswith("q") and not key.endswith("_correct"):
            qid_str = key[1:]
            if not qid_str.isdigit():
                continue

            total += 1
            qid = int(qid_str)

            user_answer = request.form.get(key)
            correct_answer = request.form.get(key + "_correct")
            is_correct = (user_answer == correct_answer)

            if is_correct:
                score += 1
                if qid < QUESTIONS_PER_SECTION:
                    beginner_score += 1
                elif qid < QUESTIONS_PER_SECTION * 2:
                    intermediate_score += 1
                else:
                    advanced_score += 1

    name = request.form.get("name")
    goal = request.form.get("goal")
    skills = request.form.get("skills")
    known_skills = request.form.get("known_skills", "")

    # ---------- ML FEATURE 1: Skill Level Prediction ----------
    prediction = predict_skill_level(beginner_score, intermediate_score, advanced_score)

    # Continuous 0-1 score that actually drives Feature 2 and Feature 3
    # below (the discrete "level" label alone isn't enough -- see the
    # docstring in ml/career_fit_model.py for why).
    proficiency_score = prediction["weighted_score"]

    # ---------- ML FEATURE 2: Career Fit Scoring ----------
    career_matches = score_careers(
        tested_skill=skills,
        proficiency_score=proficiency_score,
        career_data=career_data,
        all_skills=all_skills,
        predicted_level=prediction["level"],
        top_n=5,
    )

    # ---------- REAL DATA LOGGING ----------
    # Append this real attempt to data_store/quiz_logs.jsonl. Once enough
    # real attempts accumulate, ml/skill_level_model.py automatically
    # starts training on them instead of the synthetic bootstrap dataset.
    # Pure local file write -- no external service, no API key.
    log_attempt(
        skill=skills,
        beginner_score=beginner_score,
        intermediate_score=intermediate_score,
        advanced_score=advanced_score,
        predicted_level=prediction["level"],
        proficiency_score=proficiency_score,
    )

    return render_template(
        "score.html",
        score=score,
        total=total,
        beginner_score=beginner_score,
        intermediate_score=intermediate_score,
        advanced_score=advanced_score,
        predicted_level=prediction["level"],
        confidence=prediction["confidence"],
        probabilities=prediction["probabilities"],
        proficiency_score=proficiency_score,
        career_matches=career_matches,
        name=name,
        goal=goal,
        skills=skills,
        known_skills=known_skills
    )

# ------------------ ROADMAP ------------------

@app.route("/roadmap", methods=["POST"])
def roadmap():

    name = request.form.get("name")
    goal = request.form.get("goal")
    skill = request.form.get("skills")
    known_skills_from_form = request.form.get("known_skills", "")
    predicted_level = request.form.get("predicted_level")  # carried over from the ML prediction (Feature 1), used for display only
    proficiency_score_raw = request.form.get("proficiency_score")  # continuous 0-1 score, drives the actual pacing/ranking

    try:
        proficiency_score = float(proficiency_score_raw)
    except (TypeError, ValueError):
        proficiency_score = None

    # Support multi-skill "already known" selection from index page
    # known_skills_from_form is comma-separated additional known skills
    extra_known = [s.strip() for s in known_skills_from_form.split(",") if s.strip()]
    user_skills_list = list(dict.fromkeys([skill] + extra_known))  # dedup, preserve order

    known_roadmap, target_roadmap, courses = generate_roadmap(
        user_skills_list, goal, predicted_level=predicted_level, proficiency_score=proficiency_score
    )

    return render_template(
        "roadmap.html",
        name=name,
        goal=goal,
        predicted_level=predicted_level,
        known_roadmap=known_roadmap,
        target_roadmap=target_roadmap,
        courses=courses,
        weekly_plan=generate_weekly_plan(target_roadmap, predicted_level=predicted_level, proficiency_score=proficiency_score)
    )

# # ------------------ RUN ------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=DEBUG_MODE)
