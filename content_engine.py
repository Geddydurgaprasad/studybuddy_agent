"""
content_engine.py
------------------
Core logic for StudyBuddy Agent.

IMPORTANT: This is a RULE-BASED / TEMPLATE-BASED generator.
It does NOT call any external AI/LLM API (none available for this project).
"Intelligence" here comes from:
  - keyword extraction (simple frequency + stopword filtering)
  - sentence templates
  - a small built-in knowledge structure for common student subjects

It will produce reasonable, structured output for well-known topics
(e.g. "Photosynthesis", "Newton's Laws", "French Revolution") because
those are seeded in data/knowledge_base.json. For unknown topics, it
falls back to generic templates filled with the topic name, so output
quality will be shallow and generic. This limitation should be stated
clearly in any report or demo of this project.
"""

import json
import os
import random
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KB_PATH = os.path.join(BASE_DIR, "data", "knowledge_base.json")

STOPWORDS = {
    "the", "a", "an", "of", "in", "on", "for", "to", "and", "is", "are",
    "was", "were", "with", "by", "at", "it", "this", "that", "as", "be",
    "or", "from", "about"
}


def load_kb():
    with open(KB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def find_topic_key(topic, kb):
    """Case-insensitive match against known topics, else None."""
    topic_norm = topic.strip().lower()
    for key in kb:
        if key.lower() == topic_norm:
            return key
    # partial match fallback
    for key in kb:
        if topic_norm in key.lower() or key.lower() in topic_norm:
            return key
    return None


def extract_keywords(text, limit=5):
    words = re.findall(r"[A-Za-z]+", text.lower())
    words = [w for w in words if w not in STOPWORDS and len(w) > 3]
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    ranked = sorted(freq.items(), key=lambda x: -x[1])
    return [w for w, _ in ranked[:limit]] or [text.strip().lower()]


def generate_study_notes(topic):
    kb = load_kb()
    key = find_topic_key(topic, kb)

    if key:
        entry = kb[key]
        notes = [f"Study Notes: {key}", ""]
        notes.append(f"Definition: {entry['definition']}")
        notes.append("")
        notes.append("Key Points:")
        for point in entry["key_points"]:
            notes.append(f"  - {point}")
        if entry.get("examples"):
            notes.append("")
            notes.append("Examples:")
            for ex in entry["examples"]:
                notes.append(f"  - {ex}")
        return "\n".join(notes)

    # Generic fallback for unknown topics
    generic_templates = [
        f"{topic} is a subject/topic that students commonly study as part of their curriculum.",
        f"Understanding {topic} typically requires reviewing definitions, core concepts, and real-world examples.",
        f"Key areas to explore under {topic} include its background, main principles, and applications.",
        f"Students are encouraged to summarize {topic} in their own words and create examples to reinforce learning.",
    ]
    notes = [f"Study Notes: {topic}", "", "Note: No detailed data found for this topic in the local knowledge base.",
             "Generic guidance generated instead:", ""]
    for t in generic_templates:
        notes.append(f"  - {t}")
    return "\n".join(notes)


def generate_quiz(topic, num_questions=5):
    kb = load_kb()
    key = find_topic_key(topic, kb)
    questions = []

    if key:
        entry = kb[key]
        points = entry["key_points"]
        # Fill-in-the-blank from key points
        for i, point in enumerate(points[:num_questions]):
            words = point.split()
            # pick the longest non-stopword as the blank (better than middle-word heuristic)
            candidate_indices = [
                idx for idx, w in enumerate(words)
                if w.strip(".,").lower() not in STOPWORDS and len(w) > 3
            ]
            if not candidate_indices:
                continue
            blank_idx = max(candidate_indices, key=lambda idx: len(words[idx]))
            answer = words[blank_idx].strip(".,")
            blanked = words.copy()
            blanked[blank_idx] = "_____"
            q = " ".join(blanked)
            questions.append({
                "type": "fill_in_blank",
                "question": q,
                "answer": answer
            })

        # MCQ from definition
        distractors = entry.get("distractors", ["None of these", "All of these", "Cannot be determined"])
        mcq = {
            "type": "mcq",
            "question": f"What best defines '{key}'?",
            "options": [entry["definition"]] + distractors[:3],
            "answer": entry["definition"]
        }
        random.shuffle(mcq["options"])
        questions.append(mcq)

    else:
        keywords = extract_keywords(topic)
        for kw in keywords[:num_questions]:
            questions.append({
                "type": "fill_in_blank",
                "question": f"The term '_____' is closely related to the topic '{topic}'.",
                "answer": kw
            })

    return questions[:num_questions]


def generate_flashcards(topic, num_cards=5):
    kb = load_kb()
    key = find_topic_key(topic, kb)
    cards = []

    if key:
        entry = kb[key]
        cards.append({"front": f"What is {key}?", "back": entry["definition"]})
        for point in entry["key_points"][:num_cards - 1]:
            cards.append({"front": f"Fact about {key}:", "back": point})
    else:
        cards.append({
            "front": f"What is {topic}?",
            "back": f"No detailed definition available locally. Research {topic} using a textbook or teacher-provided resource."
        })

    return cards[:num_cards]
