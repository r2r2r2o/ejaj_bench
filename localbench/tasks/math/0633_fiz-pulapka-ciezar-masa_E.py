"""fiz-pulapka-ciezar-masa — Edge case: masa a ciężar

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _weight(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"Ziemia 98,1": ("98" in body), "Księżyc 16,2": ("16" in body)}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="fiz-pulapka-ciezar-masa", domain="fizyka", difficulty=2, lang="pl", tags=["edge"],
         title="Edge case: masa a ciężar",
         prompt=("Ciało ma masę 10 kg. Ile wynosi jego ciężar na Ziemi (g = 9,81) i na Księżycu (g = 1,62)? "
                 "Podaj w niutonach. Format: `Ziemia: X N, Księżyc: Y N`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _weight(t),
         expect="Ziemia: 98,1 N, Księżyc: 16,2 N — masa się nie zmienia, ciężar tak.")
]


def fill() -> None:
    register(_T)
