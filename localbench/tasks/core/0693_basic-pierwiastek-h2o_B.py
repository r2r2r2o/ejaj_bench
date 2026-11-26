"""basic-pierwiastek-h2o — Wiedza: wzór chemiczny

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _h2o(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"wzór H2O": ("h2o" in body.replace("₂", "2") or "h₂o" in body), "masa 18": "18" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="basic-pierwiastek-h2o", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: wzór chemiczny",
         prompt="Podaj wzór chemiczny wody i masę cząsteczkową (H=1, O=16). Format: `Wzór: X, Masa: Y u`.",
         max_tokens=150, evaluator=lambda t, _=(""): _h2o(t), expect="Wzór: H₂O, Masa: 18 u.")
]


def fill() -> None:
    register(_T)
