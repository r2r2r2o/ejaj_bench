"""alg-v-dijkstra-ujemne — Algorytmy: najkrótsza ścieżka z ujemną krawędzią

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-dijkstra-ujemne", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: najkrótsza ścieżka z ujemną krawędzią",
             prompt=(
                 "Graf ma jedną krawędź o ujemnej wadze i nie zawiera cykli ujemnych. Wyjaśnij, "
                 "dlaczego klasyczny algorytm najkrótszej ścieżki może dać błędny wynik i który "
                 "algorytm jest tu poprawny. Podaj nazwy obu."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dijkstr", "dijkstry"],
                 ["zachłann", "zachlan", "greedy", "zakłada", "nie ujemn"],
                 ["bellman", "ford"],
                 ["relaksacj", "v-1", "powtórz", "wielokrotn"],
                 ["ujemn", "negative"],
                 ["cykl", "cycle", "wykry"],
             ]),
             solution=(
                 "DIJKSTRA zakłada, że wagi są NIEUJEMNE: gdy zdejmie wierzchołek z kolejki, "
                 "traktuje jego dystans jako ostateczny — a UJEMNA krawędź może ten dystans "
                 "jeszcze poprawić, więc wynik jest błędny. Poprawny jest BELLMAN-FORD: wykonuje "
                 "V−1 rund RELAKSACJI wszystkich krawędzi, więc ujemna waga zostanie uwzględniona. "
                 "Dodatkowo po tych rundach jedna extra relaksacja wykrywa CYKL UJEMNY."
             ),
             expect="Dijkstra zakłada nieujemne wagi; Bellman-Ford z relaksacją V-1 i detekcją cyklu.")
]


def fill() -> None:
    register(_T)
