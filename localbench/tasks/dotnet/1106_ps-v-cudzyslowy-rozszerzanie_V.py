"""ps-v-cudzyslowy-rozszerzanie — PowerShell: tekst z podstawieniem raz się rozwija, raz nie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-v-cudzyslowy-rozszerzanie", domain="powershell", difficulty=4,
             tags=["statyczna"],
             title="PowerShell: tekst z podstawieniem raz się rozwija, raz nie",
             prompt=(
                 "Ten sam napis z podstawieniem zmiennej daje różne wyniki w dwóch miejscach "
                 "skryptu. Wyjaśnij regułę i jak budować teksty bezpiecznie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pojedyncz", "apostrof", "nie podstawia", "dosłown", "doslown", "literaln", "bez rozwijania"],
                 ["podwójn", "podwojn", "podstawia", "rozwija", "interpolacj", "podmienia"],
                 ["nawias", "nawias klamrow", "granic", "granice nazwy", "dwukropek", "ogranicz"],
                 ["format", "operator", "składni", "skladni", "unikaj", "nie buduj", "łączen", "laczen"],
             ]),
             solution=("Pojedyncze cudzysłowy są dosłowne, podwójne rozwijają zmienne. "
                       "Nawiasy klamrowe wyznaczają granice nazwy: ${name}: ; "
                       "dostęp do właściwości w tekście wymaga podwyrażenia $($object.Property), "
                       "a nie ${object.Property}. Operator formatu -f też pozwala budować tekst. "
                       "Dane przekazuj jako parametry zamiast tworzyć tekst polecenia."),
             expect="Pojedyncze cudzysłowy są dosłowne, podwójne interpolują. ${name}: wyznacza granice nazwy; $($object.Property) oblicza właściwość. Można użyć -f i parametrów.")
]


def fill() -> None:
    register(_T)
