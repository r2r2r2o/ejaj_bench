"""dane-pulapka-simpson — Analiza danych: paradoks Simpsona na liczbach (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-pulapka-simpson", domain="dane", difficulty=4,
             title="Analiza danych: paradoks Simpsona na liczbach (bardzo trudne)",
             prompt=("Leczenie X vs Y, dwóch grup pacjentów:\n"
                     "• Łagodni: X 90/100 wyzdrowień, Y 80/100.\n"
                     "• Ciężcy: X 10/100, Y 30/100.\n"
                     "Łącznie X ma 100/200, Y ma 110/200. Które leczenie wygrywa w każdej "
                     "warstwie osobno, a które w podsumowaniu? Czy dane pokazują paradoks Simpsona? Uzasadnij."),
             max_tokens=550,
             evaluator=must_have([
                 [["x wygrywa", "x lepsze", "x jest lepsze", "90 vs 80", "90 > 80"]],
                 [["y wygrywa", "y lepsze", "y jest lepsze", "30 vs 10", "30 > 10"]],
                 [["110/200", "55%", "110 vs 100", "110 > 100"]],
                 [["nie jest paradoks", "nie ma paradoks", "nie zachodzi paradoks", "nie pokazują paradoks", "nie pokazuje paradoks", "nie dowodzi paradoks", "nie jest to paradoks"]],
             ]),
             expect="X wygrywa u łagodnych, Y u ciężkich i łącznie. Równe proporcje grup, różne wyniki w warstwach: to nie paradoks Simpsona.",
             solution="X wygrywa w grupie łagodnych (90 vs 80), Y wygrywa u ciężkich (30 vs 10), a łącznie Y ma 110/200 czyli 55% wobec 50% X. To nie jest paradoks Simpsona: obie metody mają takie same proporcje grup, a kierunki wyników w warstwach są przeciwne, więc nie ma odwrócenia wspólnego trendu.")
]


def fill() -> None:
    register(_T)
