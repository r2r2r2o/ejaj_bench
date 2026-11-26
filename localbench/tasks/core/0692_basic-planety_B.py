"""basic-planety — Wiedza: planety Układu Słonecznego

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-planety", domain="wiedza", difficulty=1, lang="pl", title="Wiedza: planety Układu Słonecznego",
         prompt=("Wymień planety Układu Słonecznego w kolejności od Słońca, oddzielając przecinkami "
                 "(bez Plutona). Format: `Planety: A, B, ...`."),
         max_tokens=200,
         evaluator=kw([("Merkury", ["merkury", "mercury"]), ("Wenus", ["wenus", "venus"]), ("Ziemia", ["ziemia", "earth"]),
                       ("Mars", ["mars"]), ("Jowisz", ["jowisz", "jupiter"]), ("Saturn", ["saturn"]),
                       ("Uran", ["uran", "uranus"]), ("Neptun", ["neptun", "neptune"])]),
         expect="Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun.")
]


def fill() -> None:
    register(_T)
