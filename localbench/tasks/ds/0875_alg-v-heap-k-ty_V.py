"""alg-v-heap-k-ty — Algorytmy: k-ty największy element w strumieniu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-heap-k-ty", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: k-ty największy element w strumieniu",
             prompt=(
                 "Dane przychodzą strumieniem i nie mieszczą się w pamięci, a po każdej porcji "
                 "trzeba znać k-ty największy element. Opisz strukturę danych, która to "
                 "rozwiązuje, i podaj jej złożoności."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kopiec", "heap", "sterta"],
                 ["min", "najmniejsz", "odwrócon", "odwrocon"],
                 ["k element", "rozmiar k", "rozmiaru k", "k-element"],
                 ["log", "logarytm", "O(k)"],
                 ["odrzuc", "wyrzuc", "usuń korzeń", "usun korzen", "porównaj z korzeniem"],
             ]),
             solution=(
                 "KOPIEC MINIMALNY o ROZMIARZE K (K ELEMENTÓW): korzeń trzyma najmniejszy z "
                 "dotychczasowych k największych, czyli dokładnie k-ty największy. Nowy element porównujemy z "
                 "KORZENIEM — jeśli jest mniejszy, ODRZUCAMY go; jeśli większy, USUWAMY KORZEŃ "
                 "i wstawiamy nowy. Złożoność: O(LOG K) na element i O(K) pamięci, niezależnie "
                 "od długości strumienia."
             ),
             expect="Kopiec minimalny rozmiaru k; korzeń to k-ty największy, O(log k).")
]


def fill() -> None:
    register(_T)
