from flask import Flask, render_template, request, session, redirect, url_for
import json

app = Flask(__name__)
app.secret_key = "quiz_secret_key_2024"

QUESTIONS = [
    {
        "id": 1,
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Paris", "Rome"],
        "answer": "Paris",
        "category": "Geography"
    },
    {
        "id": 2,
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "Mars",
        "category": "Science"
    },
    {
        "id": 3,
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["Charles Dickens", "Jane Austen", "William Shakespeare", "Mark Twain"],
        "answer": "William Shakespeare",
        "category": "Literature"
    },
    {
        "id": 4,
        "question": "What is 12 × 12?",
        "options": ["132", "144", "124", "148"],
        "answer": "144",
        "category": "Math"
    },
    {
        "id": 5,
        "question": "Which element has the chemical symbol 'O'?",
        "options": ["Gold", "Silver", "Oxygen", "Osmium"],
        "answer": "Oxygen",
        "category": "Science"
    },
    {
        "id": 6,
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer": "Pacific",
        "category": "Geography"
    },
    {
        "id": 7,
        "question": "In what year did World War II end?",
        "options": ["1943", "1944", "1945", "1946"],
        "answer": "1945",
        "category": "History"
    },
    {
        "id": 8,
        "question": "What is the speed of light (approx)?",
        "options": ["300,000 km/s", "150,000 km/s", "450,000 km/s", "100,000 km/s"],
        "answer": "300,000 km/s",
        "category": "Science"
    },
    {
        "id": 9,
        "question": "Which country invented pizza?",
        "options": ["Greece", "Spain", "France", "Italy"],
        "answer": "Italy",
        "category": "Culture"
    },
    {
        "id": 10,
        "question": "How many sides does a hexagon have?",
        "options": ["5", "6", "7", "8"],
        "answer": "6",
        "category": "Math"
    },
]


@app.route("/")
def index():
    session.clear()
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():
    name = request.form.get("name", "").strip()
    if not name:
        return redirect(url_for("index"))
    session["name"] = name
    session["current"] = 0
    session["score"] = 0
    session["answers"] = []
    return redirect(url_for("quiz"))


@app.route("/quiz")
def quiz():
    if "name" not in session:
        return redirect(url_for("index"))
    idx = session.get("current", 0)
    if idx >= len(QUESTIONS):
        return redirect(url_for("result"))
    question = QUESTIONS[idx]
    total = len(QUESTIONS)
    return render_template("quiz.html", question=question, idx=idx, total=total,
                           name=session["name"], score=session["score"])


@app.route("/answer", methods=["POST"])
def answer():
    if "name" not in session:
        return redirect(url_for("index"))
    idx = session.get("current", 0)
    if idx >= len(QUESTIONS):
        return redirect(url_for("result"))

    selected = request.form.get("option")
    correct = QUESTIONS[idx]["answer"]
    is_correct = selected == correct

    answers = session.get("answers", [])
    answers.append({
        "question": QUESTIONS[idx]["question"],
        "selected": selected,
        "correct": correct,
        "is_correct": is_correct,
        "category": QUESTIONS[idx]["category"]
    })
    session["answers"] = answers

    if is_correct:
        session["score"] = session.get("score", 0) + 1

    session["current"] = idx + 1
    return redirect(url_for("quiz"))


@app.route("/result")
def result():
    if "name" not in session:
        return redirect(url_for("index"))
    score = session.get("score", 0)
    total = len(QUESTIONS)
    name = session.get("name", "")
    answers = session.get("answers", [])
    percent = round((score / total) * 100)

    if percent >= 80:
        grade = "Excellent! 🏆"
    elif percent >= 60:
        grade = "Good Job! 👍"
    elif percent >= 40:
        grade = "Keep Practicing! 📚"
    else:
        grade = "Try Again! 💪"

    return render_template("result.html", score=score, total=total,
                           name=name, answers=answers, percent=percent, grade=grade)


if __name__ == "__main__":
    app.run(debug=True)
