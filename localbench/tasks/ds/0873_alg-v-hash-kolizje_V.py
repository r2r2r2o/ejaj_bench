"""alg-v-hash-kolizje — Algorytmy: tablica mieszająca pod atakiem

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-hash-kolizje", domain="algorytmy", difficulty=4,
             tags=["statyczna"],
             title="Algorytmy: tablica mieszająca pod atakiem",
             prompt=(
                 "Serwer przyjmuje klucze od użytkowników i chowa je w tablicy mieszającej. "
                 "Przy dobrym haszowaniu i ograniczonym zapełnieniu oczekiwany koszt operacji jest stały; "
                 "przy spreparowanych danych rośnie do liniowego. "
                 "Wyjaśnij mechanizm i podaj dwa sposoby obrony."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kolizj", "kolizje", "kolizji"],
                 ["jedn", "tej samej", "jeden kubełek", "jeden kubelek", "lista", "łańcuch"],
                 ["liniow", "O(n)", "kwadrat", "O(n²)", "O(n2)"],
                 ["losow", "sól", "sol", "seed", "ziarno", "klucz tajny", "hmac"],
                 ["drzew", "tree", "rbtree", "uporządkowan", "drugi poziom"],
             ]),
             solution=(
                 "Atakujący dobrał klucze tak, że wszystkie trafiają do JEDNEGO kubełka — "
                 "wtedy lista KOLIZJI rośnie liniowo i operacja staje się O(N), a cała seria "
                 "O(N²). Obrona: (1) LOSOWA SÓL/ZIARNO w funkcji mieszającej, nieznana "
                 "atakującemu — nie da się z góry dobrać kolizji; (2) zamiana kubełka na "
                 "DRZEWO (np. czerwono-czarne) po przekroczeniu progu, co daje O(log N) nawet "
                 "przy celowych kolizjach."
             ),
             expect="Celowe kolizje w jednym kubełku; losowa sól i drzewo zamiast listy.")
]


def fill() -> None:
    register(_T)
