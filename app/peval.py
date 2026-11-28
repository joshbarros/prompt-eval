from __future__ import annotations

from collections.abc import Callable

Runner = Callable[[str, str], str]  # (question, rendered_prompt) -> output


def evaluate(
    cases: list[dict], variants: dict[str, str], runner: Runner, gate: float = 0.8
) -> dict:
    """Run each prompt variant over the golden set and pick a winner.

    A case passes when every `must_include` keyword is present in the output.
    """
    results: dict[str, dict] = {}
    for name, template in variants.items():
        passed = 0
        for c in cases:
            prompt = template.format(question=c["question"])
            out = runner(c["question"], prompt)
            if all(k.lower() in out.lower() for k in c.get("must_include", [])):
                passed += 1
        total = len(cases)
        rate = passed / total if total else 0.0
        results[name] = {
            "passed": passed,
            "total": total,
            "rate": round(rate, 3),
            "gate_ok": rate >= gate,
        }

    winner = max(results, key=lambda n: results[n]["rate"]) if results else None
    return {"variants": results, "winner": winner, "gate": gate}
