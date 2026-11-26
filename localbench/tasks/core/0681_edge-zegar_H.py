"""edge-zegar — Pułapka: kąt wskazówek

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _clock(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if _re.search(r"7[.,]5", body):
        return 1.0, "7,5°"
    if _re.search(r"\b7\b", body) and "stopn" in body.lower():
        return 0.7, "7 (zaokrąglone) — oczekiwano 7,5"
    return 0.0, f"oczekiwano 7,5°, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="edge-zegar", domain="logika", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: kąt wskazówek",
         prompt=("Jaki jest mniejszy kąt między wskazówkami zegara o 3:15? Podaj w stopniach. "
                 "Format: `Kąt: <liczba>°`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _clock(t),
         expect="Kąt: 7,5° — wskazówka godzinowa nie stoi na 3, o 3:15 jest na 3,25 h → 97,5°, minutowa 90°.")
]


def fill() -> None:
    register(_T)
