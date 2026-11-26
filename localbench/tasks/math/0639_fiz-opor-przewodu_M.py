"""fiz-opor-przewodu — Fizyka: opór przewodu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _resistance(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    ok = bool(_re.search(r"0\.85|0,85", body)) or bool(_re.search(r"\b85\b", body))
    return (1.0 if ok else 0.0), ("0,85 Ω" if ok else f"oczekiwano 0,85 Ω, jest {body[:60]!r}")

_T: list[Task] = [
    Task(key="fiz-opor-przewodu", domain="fizyka", difficulty=3, lang="pl", title="Fizyka: opór przewodu",
         prompt=("Przewód miedziany o długości 100 m i przekroju 2 mm². Rezystywność miedzi 0,017 Ω·mm²/m. "
                 "Ile wynosi opór? Format: `R = <liczba> Ω`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _resistance(t),
         expect="R = 0,85 Ω (ρl/S = 0,017·100/2).")
]


def fill() -> None:
    register(_T)
