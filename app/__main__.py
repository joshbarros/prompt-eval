"""Demo: A/B two prompt variants with a mock runner (swap the runner for a real LLM call)."""

from __future__ import annotations

import json

from app.peval import evaluate

CASES = [
    {"question": "What is hybrid search?", "must_include": ["BM25", "vector"]},
    {"question": "Why refuse?", "must_include": ["refuse", "hallucinat"]},
    {"question": "How do you evaluate?", "must_include": ["groundedness"]},
]

VARIANTS = {
    "terse": "Answer in one word: {question}",
    "detailed": "Answer with specifics: {question}",
}

_ANSWERS = {
    "terse": "yes",
    "detailed": "BM25 plus vector fusion; refuse to avoid hallucination; measure groundedness.",
}


def mock_runner(question: str, prompt: str) -> str:
    return _ANSWERS["terse"] if "one word" in prompt else _ANSWERS["detailed"]


if __name__ == "__main__":
    print(json.dumps(evaluate(CASES, VARIANTS, mock_runner), indent=2))
