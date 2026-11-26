"""edge-schody — Pułapka: schody

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _stairs(text: str) -> tuple[float, str]:
    import re as _re

    body = _re.sub(r"[*`]", "", (text or "").lower())
    num = r"-?\d+(?:[.,]\d+)?"
    pairs = _re.finditer(
        rf"\bkondygnacj[ae]\s*:\s*({num})(?![\w]|[.,]\d|\s*/)|"
        rf"(?<![\w.,-])({num})\s+kondygnacj(?:e|i)\b", body,
    )
    values = [m.group(1) or m.group(2) for m in pairs]
    if not values:
        return 0.0, "brak liczby kondygnacji w odpowiedzi"
    return (1.0 if all(v == "4" for v in values) else 0.0), f"oczekiwano 4; podano {values}"

_T: list[Task] = [
    Task(key="edge-schody", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: schody",
         prompt=("Wchodzisz na 4. piętro. Ile kondygnacji pokonujesz, jeśli parter to poziom 0? "
                 "Format: `Kondygnacje: <liczba>`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _stairs(t),
         expect="Kondygnacje: 4",
         solution="Kondygnacje: 4")
]


def fill() -> None:
    register(_T)
