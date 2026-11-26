"""prog-czyszczenie-kodu — Refaktoryzacja (review kodu)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_review(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    names = any(k in body for k in ("nazw", "czyteln", "l jako", "zmiennej", "l  →", "l:"))
    idiom = any(k in body for k in ("enumerate", "for x in", "list comprehension", "wyrażenie listowe", "komprehensja", "python idiom"))
    none_cmp = any(k in body for k in ("is not none", "is none", "== none", "porównani", "porownani"))
    score = (names + idiom + none_cmp) / 3
    return score, f"nazwy={names}, idiom={idiom}, 'is not None'={none_cmp}"

_T: list[Task] = [
    Task(
        key="prog-czyszczenie-kodu", domain="programowanie", difficulty=3, lang="pl",
        title="Refaktoryzacja (review kodu)",
        prompt=(
            "Wskaż trzy problemy w kodzie i zaproponuj poprawki (każda w osobnej linii, krótko):\n\n"
            "```python\n"
            "def f(l):\n"
            "    r = []\n"
            "    for i in range(len(l)):\n"
            "        if l[i] != None:\n"
            "            r.append(l[i] * 2)\n"
            "    return r\n"
            "```"
        ),
        max_tokens=700,
        evaluator=lambda text, _r=(""): _eval_review(text),
        expect="nazwy, Python idiom, 'is not None'",
    )
]


def fill() -> None:
    register(_T)
