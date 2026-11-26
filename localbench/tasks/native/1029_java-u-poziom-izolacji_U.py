"""java-u-poziom-izolacji — Java: raport widzi wiersze, których nigdy nie było

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-u-poziom-izolacji", domain="java", difficulty=5,
             title="Java: raport widzi wiersze, których nigdy nie było",
             prompt=(
                 "Raport złożony z wielu zapytań uruchamiany w trakcie pracy aplikacji pokazuje sumę, która nie "
                 "odpowiada żadnemu stanowi bazy: część wierszy już jest, część jeszcze nie. "
                 "Opisz, jaka właściwość transakcji za to odpowiada i jak wybrać poziom izolacji "
                 "świadomie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["read committed", "izolacj", "isolation"],
                 ["snapshot", "migawk", "spójn", "spojn"],
                 ["repeatable read", "powtarzaln", "serializ"],
                 ["koszt", "współbieżn", "wspolbiezn", "wycofan", "konflikt", "retry", "ponowien"],
             ]),
             solution=("Izolacja wpływa na spójność wielozapytaniowego raportu. Na przykład "
                       "w PostgreSQL READ COMMITTED tworzy migawkę dla każdej instrukcji, "
                       "więc różne zapytania mogą widzieć różne zatwierdzone stany. REPEATABLE READ "
                       "w jednej transakcji daje spójną migawkę transakcji. Zależnie od bazy i "
                       "wymagań możliwa jest serializacja; sprawdź koszty długich transakcji, "
                       "współbieżność i konieczność ponowienia po konflikcie."),
             expect="Dla wielozapytaniowego raportu dobierz izolację właściwą dla bazy; PostgreSQL REPEATABLE READ zapewnia migawkę transakcji, z kosztami długich transakcji.")
]


def fill() -> None:
    register(_T)
