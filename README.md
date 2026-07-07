# StudyBuddy Agent

A rule-based (non-AI-API) content generator for students. Given a topic, it
produces study notes, quiz questions, or flashcards.

## Important limitation
This project does NOT call any external AI/LLM API (OpenAI, Anthropic, etc.)
— none were available for this project. All "intelligence" comes from:
- A small hand-written knowledge base (`data/knowledge_base.json`) covering
  5 sample topics (Photosynthesis, Newton's Laws, French Revolution,
  Cell Structure, Pythagorean Theorem).
- Simple keyword extraction and template filling for any topic NOT in the
  knowledge base (output quality for unknown topics is generic and shallow
  by design — this is a template engine, not a language model).

## Setup
```bash
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000 in your browser.

## Project structure
```
studybuddy_agent/
├── app.py                  # Flask web app (routes, forms)
├── content_engine.py       # Core generation logic (notes/quiz/flashcards)
├── data/
│   └── knowledge_base.json # Seed data for known topics
├── templates/
│   └── index.html          # Web UI
├── static/
│   └── style.css           # Styling
├── requirements.txt
└── README.md
```

## Extending
To add more topics, add entries to `data/knowledge_base.json` following the
existing structure (`definition`, `key_points`, `examples`, `distractors`).

## Known limitations
- Unknown topics get generic, low-quality output (no real understanding).
- Quiz "fill in the blank" logic is a simple word-removal heuristic, not
  semantically aware — occasionally picks a weak blank word.
- No persistence, no user accounts, no database.
- Not production-grade; built as an academic mini-project.
