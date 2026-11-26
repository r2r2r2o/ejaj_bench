"""js-h-petla-zamkniecie — JavaScript: wszystkie funkcje z pętli widzą tę samą liczbę

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-h-petla-zamkniecie", domain="javascript", difficulty=3,
             tags=["edge", "statyczna"],
             title="JavaScript: wszystkie funkcje z pętli widzą tę samą liczbę",
             prompt=(
                 "Pętla tworzy kilka funkcji, które mają wypisać kolejny numer; po wywołaniu "
                 "wszystkie wypisują tę samą, ostatnią wartość. Wyjaśnij, dlaczego tak się "
                 "dzieje, i podaj dwa różne sposoby uzyskania oczekiwanego wyniku."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakres", "zasięg", "zasieg", "scope", "domknięc", "domkniec", "closure"],
                 ["wspóln", "wspoln", "jedna zmienn", "ta sama zmienna", "jedno wiązanie", "jedno wiazanie"],
                 ["let", "blokow", "osobne wiązanie", "osobne wiazanie", "każda iteracja", "kazda iteracja"],
                 ["kopi", "argument", "fabryk", "funkcja tworz", "opakow", "iife", "natychmiast"],
             ]),
             solution=(
                 "Funkcje ZAMYKAJĄ ZAKRES, w którym powstały, a nie wartości w chwili tworzenia. "
                 "Przy deklaracji var w pętli istnieje JEDNO WIĄZANIE zmiennej dla całej pętli, "
                 "więc wszystkie domknięcia wskazują ten sam wspólny licznik, a po zakończeniu "
                 "pętli ma on wartość ostatnią. Rozwiązania: (1) użyć LET, który tworzy OSOBNE "
                 "WIĄZANIE w KAŻDEJ iteracji; (2) przechwycić wartość przez KOPIĘ — przekazać "
                 "numer jako ARGUMENT funkcji FABRYKUJĄCEJ (albo wywołać natychmiast funkcję "
                 "anonimową). Oba sposoby dają każdemu domknięciu własną wartość."
             ),
             expect="Jedno wiązanie var dla całej pętli; let daje osobne wiązanie albo kopia przez argument.")
]


def fill() -> None:
    register(_T)
