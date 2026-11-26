"""algorytmika-h-zlozonosc-wewnetrznej-petli — Algorytmika: ile naprawdę kosztuje ta podwójna pętla (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="algorytmika-h-zlozonosc-wewnetrznej-petli", domain="algorytmika", difficulty=3,
             tags=["edge"],
             title="Algorytmika: ile naprawdę kosztuje ta podwójna pętla (H)",
             prompt=(
                 "Funkcja ma pętlę `for i in range(n)` i w środku pętlę `for j in range(i)`. "
                 "Kolega mówi „to O(n²), więc dla n = 1 000 000 będzie za wolne”. Drugi mówi, że "
                 "to tylko pół miliona operacji. Kto ma rację — i jak to policzyć bez zgadywania?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["n(n-1)/2", "n(n − 1)/2", "n * (n-1) / 2", "n²/2", "n^2/2", "suma", "szereg arytmetyczn"],
                 ["rzędu", "rzedu", "ta sama klasa", "klasa złożoności", "klasa zlozonosci", "o(n²)", "o(n^2)"],
                 ["1000000000000", "10^12", "bilion", "500 miliard", "5·10^11", "5e11", "5 * 10^11"],
                 ["pół miliona", "pol miliona", "500 000", "500000", "milion"],
                 ["stał", "stal", "czynnik", "stała multiplikatywn", "stała multiplikatywn", "dwukrot", "nie zmienia rzędu"],
             ]),
             solution=(
                 "Liczba wykonanych obrotów to 0 + 1 + … + (n−1) = n(n−1)/2, czyli w przybliżeniu "
                 "n²/2. Dla n = 1 000 000 dostajemy około 5·10^11 (500 MILIARDÓW) operacji, a nie "
                 "pół MILIONA — to drugi kolega pomylił się o sześć rzędów wielkości. Oba zdania "
                 "są jednak częściowo prawdziwe: złożoność to O(n²), bo czynnik 1/2 to STAŁA "
                 "MULTIPLIKATYWNA, która nie zmienia KLASY ZŁOŻONOŚCI (o tym mówi notacja O), ale "
                 "zmienia realny czas — stała jest ważna, gdy porównujemy dwa algorytmy tej samej "
                 "klasy. Poprawna metoda: policzyć SUMĘ po wszystkich obrotach (szereg "
                 "arytmetyczny), a nie liczyć obrotów jednej pętli. Wniosek: dla miliona elementów "
                 "to 10^12/2 operacji — za wolno praktycznie, a powód jest ilościowy, nie "
                 "jakościowy."
             ),
             expect="n(n−1)/2 ≈ n²/2 = ~5·10^11 dla miliona; klasa O(n²) bez zmian, ale stała 1/2 "
                    "ma znaczenie praktyczne.")
]


def fill() -> None:
    register(_T)
