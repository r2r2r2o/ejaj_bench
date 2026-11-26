"""alg-h-sortowanie-stabilne — Algorytmy: stabilność sortowania w praktyce

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-h-sortowanie-stabilne", domain="algorytmy", difficulty=3,
             tags=["edge", "statyczna"],
             title="Algorytmy: stabilność sortowania w praktyce",
             prompt=(
                 "Sortujesz listę rekordów po jednym polu, a potem wynik sortujesz po drugim. "
                 "Okazuje się, że pierwsze sortowanie przestało mieć znaczenie. Wyjaśnij dlaczego "
                 "i wskaż, którego algorytmu użyć, by zachować oba porządki. Podaj nazwy."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["stabiln", "stabilność"],
                 ["zachowuje kolejność", "zachowana", "remis", "równych", "rownych"],
                 ["merge", "scalanie", "timsort", "insertion", "wstawianie"],
                 ["quick", "szybkie", "heapsort", "kopcowanie", "niestabiln"],
             ]),
             solution=(
                 "To kwestia STABILNOŚCI sortowania. Algorytm stabilny zachowuje pierwotną "
                 "kolejność elementów o RÓWNYCH kluczach, więc drugie sortowanie nie niszczy "
                 "pierwszego porządku. SORTOWANIE PRZEZ SCALANIE (merge sort), wstawianie "
                 "(insertion sort) i Timsort są stabilne. QUICKSORT i HEAPSORT są NIESTABILNE — "
                 "przy równych kluczach mogą przestawić elementy dowolnie."
             ),
             expect="Stabilność rozstrzyga; merge sort/Timsort stabilne, quicksort niestabilny.")
]


def fill() -> None:
    register(_T)
