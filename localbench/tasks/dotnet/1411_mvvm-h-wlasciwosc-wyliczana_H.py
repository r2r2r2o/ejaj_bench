"""mvvm-h-wlasciwosc-wyliczana — MVVM: pole podsumowania pokazuje nieaktualną sumę

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-h-wlasciwosc-wyliczana", domain="mvvm", difficulty=3,
             tags=["edge", "statyczna"],
             title="MVVM: pole podsumowania pokazuje nieaktualną sumę",
             prompt=(
                 "Pole z sumą dwóch innych pól nie zmienia się, gdy zmienia się którekolwiek z "
                 "nich. Wyjaśnij, jak powinna działać wartość zależna i czego brakuje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # B.2s: FAŁSZYWY POZYTYW pełnego punktu. Odpowiedź 20261112-123120
                 # NIEPOPRAWNA MERYTORYCZNIE („suma dwóch pól jest stała… brakuje
                 # przykładu liczbowego" — czyli mówi o x+y=const, a nie o wartości
                 # wyliczanej w MVVM) dostawała 4/4, bo grupy łapały słowa-śmieci:
                 # „zależn" („zmienna niezależna"), „zmian" („zmienia się"),
                 # „zmiennych", „reaguj" („reaguje na zmianę"). Słowo „zmian" było
                 # wręcz w DWÓCH grupach naraz. Teraz grupy wymagają MECHANIZMU MVVM.
                 ["wyliczan", "obliczan", "pochodn", "getter", "computed",
                  "wartość zależna", "wartosc zalezna"],
                 ["powiadomien", "notyfikacj", "sygnał", "sygnal", "event",
                  "propertychanged", "inotify", "raiseproperty"],
                 ["składnik", "skladnik", "źródł", "zrodl", "pola składowe",
                  "pola skladowe", "pole składowe", "pole skladowe", "pól składow",
                  "pol skladow", "wejści", "wejsci", "pole zależne"],
                 ["setter", "ustawiani", "podnies", "reaguj", "nasłuch", "nasluch",
                  "raise", "onproperty"],
             ]),
             solution=(
                 "Wartość zależna powinna być WYLICZANA z pozostałych, a nie przechowywana w "
                 "osobnym polu — wtedy nie może się rozjechać. Ale wyliczenie samo nie wystarcza: "
                 "widok odświeży się tylko wtedy, gdy dostanie POWIADOMIENIE o zmianie. Oznacza "
                 "to, że zmiana któregokolwiek SKŁADNIKA musi wywołać powiadomienie także dla "
                 "pola sumy. Typowe miejsce: w SETTERZE każdego składnika. Drugi wariant błędu: "
                 "pole sumy istnieje jako zwykłe pole i jest przeliczane tylko w jednym miejscu, "
                 "więc każda inna ścieżka zmiany je omija."
             ),
             expect="Wartość wyliczana zamiast przechowywanej; powiadomienie dla niej przy zmianie każdego składnika.")
]


def fill() -> None:
    register(_T)
