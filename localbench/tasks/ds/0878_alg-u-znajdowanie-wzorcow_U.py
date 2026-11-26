"""alg-u-znajdowanie-wzorcow — Algorytmy: wyszukiwanie wzorca bez cofania

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-u-znajdowanie-wzorcow", domain="algorytmy", difficulty=5,
             tags=["statyczna"],
             title="Algorytmy: wyszukiwanie wzorca bez cofania",
             prompt=(
                 "Szukasz wzorca w tekście i nie chcesz, by w najgorszym przypadku czas rósł "
                 "kwadratowo. Opisz metodę, która tego unika, wyjaśnij rolę tablicy przesunięć "
                 "i podaj złożoność."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["kmp", "knuth", "morris", "pratt"],
                 ["prefiks", "prefiksowo", "pi", "funkcja prefiksu", "najdłuższy właściwy"],
                 ["cofni", "backtrack", "nie przesuwa wskaźnika tekstu", "bez cofania"],
                 ["liniow", "O(n+m)", "O(n + m)"],
                 ["najgorsz", "pesymistyczn"],
             ]),
             solution=(
                 "Algorytm KMP (KNUTH-MORRIS-PRATT) NIE COFA wskaźnika tekstu (BEZ COFANIA): po niezgodności "
                 "przesuwa wzorzec, korzystając z TABLICY PREFIKSÓW (funkcji PI). Tablica mówi, "
                 "jaki NAJ DŁUŻSZY WŁAŚCIWY prefiks wzorca jest jednocześnie jego sufiksem na "
                 "pozycji niezgodności. Dzięki temu każdy znak tekstu czytamy raz — złożoność "
                 "LINIOWA O(N+M) również w NAJGORSZYM przypadku, w odróżnieniu od naiwnego "
                 "dopasowania, które cofa i daje O(N·M)."
             ),
             expect="KMP z tablicą prefiksów; brak cofania, O(n+m) w najgorszym przypadku.")
]


def fill() -> None:
    register(_T)
