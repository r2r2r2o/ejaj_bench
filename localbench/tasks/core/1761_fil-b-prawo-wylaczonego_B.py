"""fil-b-prawo-wylaczonego — Logika: prawo wyłączonego środka

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-b-prawo-wylaczonego", domain="filozofia", difficulty=1,
             title="Logika: prawo wyłączonego środka",
             prompt=(
                 "Jak nazywa się prawo głoszące, że każde zdanie jest albo prawdziwe, "
                 "albo fałszywe — trzeciej możliwości nie ma? Podaj nazwę."
             ),
             max_tokens=200,
             evaluator=must_have([["wyłączonego środka", "wyłączony środek",
                                   "tertium non datur", "wylaczonego srodka", "dwuwartościowości", "dwuwartosciowosci", "biwalencj"]]),
             solution="Prawo wyłączonego środka (łac. tertium non datur).",
             expect="Prawo wyłączonego środka (łac. tertium non datur).")
]


def fill() -> None:
    register(_T)
