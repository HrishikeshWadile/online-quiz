from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

questions = [
    {"id": 1, "question": "What is Docker?"},
    {"id": 2, "question": "What is Jenkins?"}
]

@app.route('/')
def home():
    return render_template('index.html', questions=questions)

@app.route('/submit', methods=['POST'])
def submit():
    data = request.form
    answers = {
        "q1": data.get("q1"),
        "q2": data.get("q2")
    }
    return render_template("result.html", answers=answers)

@app.route('/api/questions')
def api_questions():
    return jsonify(questions)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)