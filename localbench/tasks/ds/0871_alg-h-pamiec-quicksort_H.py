"""alg-h-pamiec-quicksort — Algorytmy: quicksort bez rekurencji ogonowej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-h-pamiec-quicksort", domain="algorytmy", difficulty=3,
             tags=["edge", "statyczna"],
             title="Algorytmy: quicksort bez rekurencji ogonowej",
             prompt=(
                 "Implementacja sortowania szybkiego na tablicy 10 mln elementów kończy się "
                 "przepełnieniem stosu, choć teoretycznie głębokość rekurencji powinna być "
                 "logarytmiczna. Wyjaśnij, kiedy głębokość wymyka się spod kontroli i jak to "
                 "naprawić, nie zmieniając algorytmu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["najgorszym", "pesymistyczn", "zły pivot", "zly pivot", "niezbalansowan"],
                 ["n-1", "liniow", "O(n)", "posortowan"],
                 ["rekurencj", "ogonow", "tail"],
                 ["mniejsz", "krótsz", "krotsz", "pierwsz", "od ogona"],
                 ["stos", "stack", "log(n)", "logarytm"],
             ]),
             solution=(
                 "Głębokość jest logarytmiczna tylko PRZY ZBALANSOWANYM podziale. Przy ZŁYM "
                 "wyborze pivota (np. pierwszy element w danych POSORTOWANYCH) podział jest "
                 "skrajnie NIEZBALANSOWANY: rekurencja schodzi N-1 poziomów, czyli LI NIOWO — "
                 "i to zapełnia STOS. Naprawa bez zmiany algorytmu: rekurencja OGONOWA na "
                 "MNIEJSZEJ części, a większą obsłużyć iteracyjnie — wtedy głębokość jest "
                 "ograniczona przez LOG(N) niezależnie od jakości podziału."
             ),
             expect="Niezbalansowany podział daje N-1 poziomów; rekurencja na mniejszej części.")
]


def fill() -> None:
    register(_T)
