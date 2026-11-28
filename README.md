# prompt-eval

A/B evaluate **prompt variants** against a golden set and pick a winner — with a gate.

![license](https://img.shields.io/badge/license-MIT-blue)
![python](https://img.shields.io/badge/python-3.11%2B-blue)
![CI](https://github.com/joshbarros/prompt-eval/actions/workflows/ci.yml/badge.svg)

## Why

"Which prompt is better?" is usually answered by vibes. Here it is a table: each variant is scored
over the golden set, and the winner is the one that passes the most cases. Below the gate, it's a fail.

## Use

```python
from app.peval import evaluate

variants = {
    "terse": "Answer in one word: {question}",
    "detailed": "Answer with specifics: {question}",
}
# runner(question, rendered_prompt) -> model output
result = evaluate(cases, variants, runner, gate=0.8)
print(result["winner"], result["variants"])
```

```bash
uv run python -m app   # demo with a mock runner
```

Swap `mock_runner` for a real OpenRouter call and this becomes a prompt-regression gate in CI.
