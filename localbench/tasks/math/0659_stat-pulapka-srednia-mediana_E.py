"""stat-pulapka-srednia-mediana — Edge case: średnia vs mediana

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _salary(text: str) -> tuple[float, str]:
    body = (text or "").replace(" ", "").replace("\u00a0", "")
    checks = {"średnia 7600": "7600" in body, "mediana 4000": "4000" in body,
              "wybór mediany": "mediana" in body.lower()}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="stat-pulapka-srednia-mediana", domain="statystyka", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: średnia vs mediana",
         prompt=("W firmie 9 osób zarabia 4000 zł, a prezes 40 000 zł. Podaj średnią i medianę oraz wskaż, "
                 "która miara lepiej opisuje „typową” pensję. Format: `średnia: X, mediana: Y`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _salary(t),
         expect="średnia: 7600, mediana: 4000 — mediana lepiej opisuje typową pensję (średnią zawyża outlier).")
]


def fill() -> None:
    register(_T)
