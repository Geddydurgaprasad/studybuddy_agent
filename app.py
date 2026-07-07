"""
app.py
------
Flask web interface for the StudyBuddy Agent (rule-based student content generator).
Run with: python app.py
Then open http://localhost:5000 in a browser.
"""

from flask import Flask, render_template, request
import content_engine as engine

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    topic = ""
    content_type = "notes"

    if request.method == "POST":
        topic = request.form.get("topic", "").strip()
        content_type = request.form.get("content_type", "notes")

        if topic:
            if content_type == "notes":
                result = engine.generate_study_notes(topic)
            elif content_type == "quiz":
                result = engine.generate_quiz(topic)
            elif content_type == "flashcards":
                result = engine.generate_flashcards(topic)

    return render_template(
        "index.html",
        result=result,
        topic=topic,
        content_type=content_type
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
