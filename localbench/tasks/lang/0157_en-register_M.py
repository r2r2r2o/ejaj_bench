"""en-register — Formal register rewrite

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.tasks._internal.english_review import formal_content

EN_SYSTEM = "You are a precise English-language assistant. Answer only what is asked, in English."

def _eval_formal_en(text: str) -> tuple[float, str]:
    # Odpowiedź bywa w bloku kodu — ogrodzenie i język nie są częścią listu,
    # a przez nie „Dear" nie stało na początku i formalność wychodziła False.
    body = re.sub(r"```[A-Za-z0-9_+-]*", " ", text or "").replace("`", " ").strip()
    words = re.findall(r"[A-Za-z']+", body)
    n = len(words)
    formal = body.lower().startswith("dear")
    low = " " + body.lower() + " "
    slang = [
        s for s in (" ur ", " ur,", "asap", " pls", "hey", " u ", "gonna", "broken again")
        if s in low
    ]
    polite = any(k in body.lower() for k in ("would", "could", "kindly", "please", "appreciate"))
    if n > 35:
        return 0.0, f"{n} words (limit 35)"
    # Brak slangu nie może dawać punktów sam z siebie: „Sorry, I can't help." nie ma
    # slangu i dostawało 0,3. Wymagamy formalnego otwarcia i uprzejmości.
    score = (0.55 * formal + 0.45 * polite) if not slang else 0.0
    return score, f"{n} words, Dear={formal}, slang={slang or 'none'}, polite={polite}"

_T: list[Task] = [
    Task(
        key="en-register", domain="angielski", difficulty=3, lang="en", system=EN_SYSTEM,
        title="Formal register rewrite",
        prompt=(
            "Rewrite this message as a formal email body (max 35 words, must start with 'Dear'):\n"
            "`hey, ur build is broken again, fix it asap pls, we're blocked`"
        ),
        max_tokens=300,
        evaluator=lambda text, _r="": formal_content(_eval_formal_en)(text, _r),
        expect="Dear Team, could you please investigate the failing build? We are blocked and would appreciate a quick fix. Thank you.",
    )
]


def fill() -> None:
    register(_T)
