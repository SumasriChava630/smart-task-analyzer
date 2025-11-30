📌 Smart Task Analyzer — README.md

A mini full-stack application that intelligently scores and prioritizes tasks based on urgency, importance, effort, and optional dependencies.
Built using Python, Django, JavaScript, HTML, CSS.
y is it taking this much time for the command git add.
🚀 Overview

The Smart Task Analyzer helps users understand which tasks they should work on first.
It uses a configurable scoring algorithm that evaluates each task based on:

Urgency → how soon it is due

Importance → user-given rating (1–10)

Effort → estimated hours

Dependencies → optional list of tasks blocking it

Strategy → different weighting modes

Bonus: Suggest endpoint returning the top 3 tasks to work on

This project demonstrates algorithm design, clean backend code, frontend integration, and critical thinking, as required in the assessment. 

Singularium_Internship_Assignme…

🛠️ Tech Stack

Backend: Python 3.x, Django 5, Django REST Framework

Frontend: HTML, CSS, JavaScript

Database: SQLite (default Django)

📁 Project Structure
task-analyzer/
│
├── backend/
│   ├── manage.py
│   ├── task_analyzer/
│   ├── tasks/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── scoring.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── utils.py
│   ├── db.sqlite3
│   └── requirements.txt
│
└── frontend/
    ├── index.html
    ├── styles.css
    └── script.js

⚙️ Setup Instructions
1️⃣ Create virtual environment
cd backend
python -m venv venv
venv\Scripts\activate      # Windows

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Run migrations
python manage.py makemigrations
python manage.py migrate

4️⃣ Start backend
python manage.py runserver


Runs at:

http://127.0.0.1:8000/

5️⃣ Run frontend
cd frontend
python -m http.server 5500


Runs at:

http://127.0.0.1:5500/

🧠 Algorithm Explanation (Simplified)

Each task is given a priority score (0–100) based on four major factors.

1️⃣ Urgency (0–40 points)

Closer due dates → higher score.

urgency = max(0, 40 - (days_left * 2))

2️⃣ Importance (0–30 points)

Importance (1–10) is scaled:

importance_score = importance * 3

3️⃣ Effort Penalty (0–20 points)

Higher effort → lower priority.

effort_penalty = min(20, estimated_hours * 2)

4️⃣ Strategy-based weighting
Strategy	Boost Applied
smart (default)	Balanced scoring
urgent	Urgency × 1.2
high_importance	Importance × 1.3
effort	Low-effort tasks prioritized

Final score:

final = urgency + importance_score - effort_penalty
normalized = 0–100

🔌 API Endpoints
✔️ POST — Analyze Tasks
POST /api/tasks/analyze/?strategy=smart


Request:

{
  "tasks": [
    { "title": "Fix bug", "due_date": "2025-12-01", "estimated_hours": 3, "importance": 8 }
  ]
}


Response:

{
  "tasks": [
    {
      "title": "Fix bug",
      "score": 82,
      "explanation": "Urgency=30, Importance=24, Effort Penalty=6, Strategy=smart"
    }
  ]
}

✔️ POST — Suggest Top 3 Tasks
POST /api/tasks/suggest/


Response example:

{
  "suggestions": [
    { "title": "API Development", "score": 91 },
    { "title": "Testing", "score": 78 },
    { "title": "Documentation", "score": 52 }
  ]
}

🎨 Frontend Features

✔ Add individual tasks
✔ Bulk JSON input
✔ Dropdown to choose strategy
✔ Color-coded results (High / Medium / Low)
✔ Beautiful UI using clean cards & modern layout
✔ Loading state + toast notifications
✔ Responsive design

🧪 Unit Tests (Sample)

Inside backend/tasks/tests.py:

from django.test import TestCase
from tasks.scoring import compute_priority_score
from datetime import date, timedelta

class ScoringTests(TestCase):
    def test_urgent_high_importance(self):
        task = type("T", (), {
            "due_date": date.today(),
            "importance": 10,
            "estimated_hours": 1
        })
        score, _ = compute_priority_score(task, "smart")
        self.assertGreater(score, 80)

    def test_low_importance_future_task(self):
        task = type("T", (), {
            "due_date": date.today() + timedelta(days=30),
            "importance": 1,
            "estimated_hours": 5
        })
        score, _ = compute_priority_score(task, "smart")
        self.assertLess(score, 30)

📝 Design Decisions

Balanced scoring system to handle urgency, importance, effort

Strategy-specific flexibility lets user decide their priorities

Simple JSON-based task input keeps UI fast and lightweight

Dependency support prepared (optional in UI)

Temp object used for clean scoring function compatibility

Clear backend separation: scoring logic, utils, views

⏳ Time Breakdown
Task	Time
Reading & planning	20 min
Backend API + scoring	1 hr 20 min
Frontend design & JS	1 hr
UI polishing	30 min
Testing & debugging	30 min
Writing README	20 min
🚀 Future Improvements

Visual dependency graph

Weekend-aware urgency model

Eisenhower Matrix UX

Machine learning–based prioritization

Task history + learning system

✔️ Submission

Push to a public GitHub repository:

git add .
git commit -m "Smart Task Analyzer - Complete Assignment"
git push origin main