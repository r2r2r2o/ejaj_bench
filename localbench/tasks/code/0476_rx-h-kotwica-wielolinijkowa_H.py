"""rx-h-kotwica-wielolinijkowa — Regex: kotwice w tekście wielolinijkowym

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-h-kotwica-wielolinijkowa", domain="regex", difficulty=3, tags=["edge", "statyczna"],
             title="Regex: kotwice w tekście wielolinijkowym",
             prompt=(
                 "Wzorzec z kotwicą początku działa na jednej linii, a na całym pliku dopasowuje "
                 "tylko pierwszy fragment. Wyjaśnij, co trzeba włączyć."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["flagi", "tryb", "opcj"],
                 ["multiline", "wielolinijkow", "m."],
                 ["nowej linii", "\\n", "koniec linii"],
             ]),
             solution=(
                 "Kotwica początku i końca odnosi się domyślnie do CAŁEGO tekstu, nie do każdej "
                 "linii — dlatego dopasowanie wypada raz. Trzeba włączyć tryb WIELOLINIJKOWY "
                 "(flaga `m`), wtedy kotwice działają przy każdym znaku NOWEJ LINII. Osobna flaga "
                 "`s` (dotall/singleline) zmienia znaczenie kropki, żeby obejmowała również "
                 "przejścia do nowej linii — to druga, często mylona opcja. Nazwy flag bywają "
                 "odwrócone między językami, więc warto sprawdzić dokumentację konkretnej "
                 "biblioteki."
             ),
             expect="Flaga m rozciąga kotwice na linie; flaga s zmienia kropkę.")
]


def fill() -> None:
    register(_T)
