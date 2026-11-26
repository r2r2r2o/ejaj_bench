"""en-article-choice — Articles a/an/the

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

def _eval_articles(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    g1 = bool(re.search(r"1\)\s*an\b", body))
    g2 = bool(re.search(r"2\)\s*the\b", body))
    g3 = bool(re.search(r"3\)\s*an\b", body))
    return (g1 + g2 + g3) / 3, f"1={g1}, 2={g2}, 3={g3}"

_T: list[Task] = [
    Task(
        key="en-article-choice", domain="angielski", difficulty=1, lang="en", system=EN_SYSTEM,
        title="Articles a/an/the",
        prompt=(
            "Fill in the blanks with the correct article (or `—` if none is needed):\n"
            "1) I saw ___ elephant. 2) ___ sun rises in the east. 3) She is ___ engineer.\n"
            "Format: `1) ..., 2) ..., 3) ...`."
        ),
        max_tokens=150,
        evaluator=lambda text, _r=(""): _eval_articles(text),
        expect="1) an, 2) The, 3) an",
    )
]


def fill() -> None:
    register(_T)
