"""bash-v-pulapka-trap — Bash: sprzątanie po przerwaniu (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-v-pulapka-trap", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: sprzątanie po przerwaniu (very hard)",
             prompt=(
                 "Skrypt tworzy katalog tymczasowy, ale po Ctrl+C zostawia śmieci. Jak zapewnić "
                 "sprzątanie w każdym scenariuszu wyjścia?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["trap", "pułapk", "pulapk", "signal"],
                 ["exit", "exitu", "na wyjściu", "on exit"],
                 ["int", "term", "hup", "sygnał", "sygnal", "ctrl+c"],
                 ["mktemp", "temp", "tymczasow"],
                 ["trap -", "wyłącz trap", "wylacz trap", "reset trap", "nie dziedzicz"],
             ]),
             solution=(
                 "Trzeba ustawić `trap` na `EXIT` (sprząta przy każdym wyjściu: normalnym, "
                 "przez `exit`, błąd) oraz osobno na `INT`/`TERM`/`HUP` (Ctrl+C, kill). Katalog "
                 "tworzyć przez `mktemp -d`, żeby nazwa była unikalna. Ważne: w funkcji "
                 "sprzątającej zrobić `trap - EXIT` przed własnym wyjściem, inaczej trap może "
                 "odpalić się rekurencyjnie."
             ),
             expect="trap na EXIT + INT/TERM; mktemp -d; trap - EXIT w sprzątaniu.")
]


def fill() -> None:
    register(_T)
