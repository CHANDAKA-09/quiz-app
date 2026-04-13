from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secretkey123"

# Quiz Data
questions = [
    {
        "question": "What does CPU stand for?",
        "options": ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit", "Central Processor Utility"],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which company developed the Windows operating system?",
        "options": ["Apple", "Google", "Microsoft", "IBM"],
        "answer": "Microsoft"
    },
    {
        "question": "What does HTML stand for?",
        "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Hyperlink and Text Management Language", "Home Tool Markup Language"],
        "answer": "Hyper Text Markup Language"
    },
    {
        "question": "Which device is used to connect computers to a network?",
        "options": ["Router", "Monitor", "Keyboard", "Printer"],
        "answer": "Router"
    },
    {
        "question": "What is the brain of the computer?",
        "options": ["RAM", "Hard Drive", "CPU", "GPU"],
        "answer": "CPU"
    },
    {
        "question": "Which programming language is mainly used for web development?",
        "options": ["Python", "Java", "JavaScript", "C++"],
        "answer": "JavaScript"
    },
    {
        "question": "What does RAM stand for?",
        "options": ["Read Access Memory", "Random Access Memory", "Run Access Memory", "Real Application Memory"],
        "answer": "Random Access Memory"
    },
    {
        "question": "Which company created the Android operating system?",
        "options": ["Apple", "Microsoft", "Google", "Samsung"],
        "answer": "Google"
    },
    {
        "question": "What is used to store data permanently?",
        "options": ["RAM", "Cache", "Hard Drive", "Register"],
        "answer": "Hard Drive"
    },
    {
        "question": "Which of these is an input device?",
        "options": ["Monitor", "Printer", "Keyboard", "Speaker"],
        "answer": "Keyboard"
    }

]
@app.route("/")
def index():
    session.clear()
    session["score"] = 0
    session["q_index"] = 0
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "q_index" not in session:
        return redirect(url_for("index"))

    q_index = session["q_index"]

    if request.method == "POST":
        selected = request.form.get("option")

        if selected and selected == questions[q_index]["answer"]:
            session["score"] += 1

        session["q_index"] += 1
        return redirect(url_for("quiz"))

    if q_index >= len(questions):
        return redirect(url_for("result"))

    return render_template(
        "quiz.html",
        question=questions[q_index],
        q_num=q_index + 1,
        total=len(questions)
    )

@app.route("/result")
def result():
    if "score" not in session:
        return redirect(url_for("index"))

    return render_template(
        "result.html",
        score=session["score"],
        total=len(questions)
    )

if __name__ == "__main__":
    app.run(debug=True)