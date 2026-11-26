"""basic-pole-kola — Matematyka: pole koła

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _circle(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if _re.search(r"28[.,]2[0-9]", body) or _re.search(r"\b28\b", body):
        return 1.0, "≈28,26"
    if _re.search(r"28[.,]3", body):
        return 0.5, "28,3 — zaokrąglenie π do 3,14 daje 28,26"
    return 0.0, f"oczekiwano 28,26, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="basic-pole-kola", domain="matematyka", difficulty=1, lang="pl", title="Matematyka: pole koła",
         prompt="Koło o promieniu 3. Podaj pole (π ≈ 3,14). Format: `Pole: <liczba>`.",
         max_tokens=150, evaluator=lambda t, _=(""): _circle(t), expect="Pole: 28,26 (πr²).")
]


def fill() -> None:
    register(_T)
