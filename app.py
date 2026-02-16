from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

questions = [
    {
        "question": "Tell me about yourself.",
        "keywords": ["background", "skills", "experience", "education"]
    },
    {
        "question": "Why should we hire you?",
        "keywords": ["skills", "value", "contribute", "team", "company"]
    },
    {
        "question": "What are your strengths?",
        "keywords": ["strength", "hardworking", "leadership", "problem", "communication"]
    },
    {
        "question": "What are your weaknesses?",
        "keywords": ["improve", "learning", "growth", "working"]
    },
    {
        "question": "Where do you see yourself in 5 years?",
        "keywords": ["growth", "career", "goal", "develop", "future"]
    },
    {
        "question": "Describe a challenging situation you handled.",
        "keywords": ["challenge", "solution", "problem", "handled", "result"]
    },
    {
        "question": "Why do you want this job?",
        "keywords": ["interest", "passion", "growth", "opportunity", "skills"]
    },
    {
        "question": "How do you handle pressure?",
        "keywords": ["calm", "manage", "focus", "prioritize", "solution"]
    },
    {
        "question": "Are you a team player?",
        "keywords": ["team", "collaboration", "support", "communication"]
    },
    {
        "question": "Do you have any questions for us?",
        "keywords": ["company", "growth", "role", "future", "learning"]
    }
]

current_index = 0
total_score = 0
answered = 0
skipped = 0


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/start')
def start():
    global current_index, total_score, answered, skipped
    current_index = 0
    total_score = 0
    answered = 0
    skipped = 0

    return jsonify({
        "question": questions[current_index]["question"]
    })


@app.route('/submit', methods=['POST'])
def submit():
    global current_index, total_score, answered

    data = request.json
    user_answer = data['answer'].lower()

    keywords = questions[current_index]["keywords"]

    # Accurate keyword match
    match_count = sum(1 for word in keywords if word in user_answer)

    # Minimum 2 keyword matches required to score
    if match_count >= 2:
        total_score += 1

    answered += 1
    current_index += 1

    if current_index >= len(questions):
        return jsonify({"completed": True})

    return jsonify({
        "question": questions[current_index]["question"]
    })


@app.route('/skip', methods=['POST'])
def skip():
    global current_index, skipped

    skipped += 1
    current_index += 1

    if current_index >= len(questions):
        return jsonify({"completed": True})

    return jsonify({
        "question": questions[current_index]["question"]
    })


@app.route('/result')
def result():
    total_questions = len(questions)
    percentage = round((total_score / total_questions) * 100)

    return jsonify({
        "total_questions": total_questions,
        "answered": answered,
        "skipped": skipped,
        "percentage": percentage
    })


if __name__ == '__main__':
    app.run(debug=True)
