# AI-Powered Learning Path Generator

A Flask web app that tests your skill level with a quiz, then uses Machine Learning to build a personalized study roadmap for your career goal.

## 🚀 What It Does

- User picks a **career goal** and a **skill** to be tested on
- App generates a **30-question quiz** (10 Beginner + 10 Intermediate + 10 Advanced) — random every time
- ML predicts the user's **real skill level** (not just a raw score)
- App suggests the **top 5 best-fit careers** based on quiz performance
- App builds a **personalized roadmap** + **week-by-week study plan** for the chosen career

## 🧠 Machine Learning Features

| Feature | What it does | Model used |
|---|---|---|
| Skill Level Prediction | Predicts Beginner / Intermediate / Advanced based on quiz pattern | RandomForestClassifier |
| Career Fit Scoring | Ranks careers by best match to tested skill | Cosine Similarity |
| Roadmap Personalization | Orders and paces missing skills based on score | RandomForestRegressor |

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Machine Learning:** scikit-learn, NumPy, joblib
- **Frontend:** HTML, CSS (Jinja2 templates)
- **Deployment:** Gunicorn

## 📁 Project Structure

├── app.py → Main Flask app (routes)
├── data.py → Career & skill data, quiz questions
├── ml/ → All ML model code
├── templates/ → HTML pages
├── static/ → CSS
├── requirements.txt → Python dependencies
└── procfile → Deployment config


## ⚙️ How to Run Locally

1. Clone the repo
```bash
   git clone https://github.com/Dhruvika16/AI-Learning-Path-Generator.git
   cd AI-Learning-Path-Generator
```

2. Create a virtual environment
```bash
   python -m venv venv
   venv\Scripts\activate
```

3. Install dependencies
```bash
   pip install -r requirements.txt
```

4. Run the app
```bash
   python app.py
```

5. Open in browser

http://localhost:5000


✅ No API keys needed — models train automatically on first run.

## 👩‍💻 Author

**Dhruvika**
CSE (AI & ML) — Stanley College of Engineering & Technology for Women, Osmania University