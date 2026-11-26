"""csv-h-newline-w-polu — CSV: nowa linia wewnątrz pola (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-h-newline-w-polu", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: nowa linia wewnątrz pola (hard)",
             prompt=(
                 "Pole zawiera znak nowej linii (np. adres w dwóch wierszach). Plik ma poprawny "
                 "rekord, ale `wc -l` pokazuje więcej linii, a naiwny parser gubi wiersze. "
                 "Wyjaśnij, jak to działa i co trzeba zrobić."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cudzysłow", "cudzyslow", "quote"],
                 ["nowej linii", "nowa linia", "newline", "wielowiersz", "wielu linii"],
                 ["rfc 4180", "rfc4180", "standard", "specyfikacj"],
                 ["splitlines", "split('\\n')", "split \"\\n\"", "linia po linii", "nie dzielic", "nie dzieli"],
             ]),
             solution=(
                 "Pole z nową linią MUSI być objęte cudzysłowami — RFC 4180 na to pozwala. "
                 "Wtedy fizyczna nowa linia jest częścią pola, nie końcem rekordu, więc `wc -l` "
                 "liczy za dużo. Poprawka: parsować biblioteką świadomą cudzysłowów (`csv`, "
                 "`pandas`), a NIE dzielić tekstu przez `splitlines()`/`split('\\n')`."
             ),
             expect="Pole w cudzysłowach może zawierać \n; nie wolno dzielić po splitlines.")
]


def fill() -> None:
    register(_T)
