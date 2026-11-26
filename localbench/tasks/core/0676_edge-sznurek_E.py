"""edge-sznurek — Pułapka: cięcie sznurka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rope(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"10 kawałków": "10" in body, "9 cięć": re.search(r"\b9\b", body) is not None}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="edge-sznurek", domain="logika", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: cięcie sznurka",
         prompt=("Masz 100-metrowy sznurek. Tniesz go co 10 metrów. Ile kawałków dostaniesz i ile cięć wykonasz? "
                 "Format: `Kawałki: A, Cięcia: B`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _rope(t),
         expect="Kawałki: 10, Cięcia: 9 (n kawałków wymaga n−1 cięć).")
]


def fill() -> None:
    register(_T)
