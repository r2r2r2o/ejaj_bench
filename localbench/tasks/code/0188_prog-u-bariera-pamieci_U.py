"""prog-u-bariera-pamieci — Programowanie: bariera pamięci, której nie widać w kodzie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-u-bariera-pamieci", domain="programowanie", difficulty=5,
             tags=["edge"],
             title="Programowanie: bariera pamięci, której nie widać w kodzie (U)",
             prompt=(
                 "W dwóch wątkach jeden ustawia `dane = 42`, potem `gotowe = True`; drugi czeka "
                 "`while not gotowe: pass`, a potem czyta `dane`. Na maszynie jednordzeniowej "
                 "działa, na wielordzeniowej potrafi zwrócić 0. Wyjaśnij, dlaczego kompilator i "
                 "procesor mogą zamienić te zapisy miejscami i dlaczego `volatile` tego nie "
                 "naprawia, a także co naprawdę trzeba zastosować."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["przestaw", "zamian", "reorder", "inna kolejn", "odwrotn kolejn", "nie zachow"],
                 ["optymalizacj", "poza kolejn", "out of order", "bufor zapisu", "bufory zapisu"],
                 ["volatile"],
                 ["acquire", "release", "barier", "memory barrier", "atomic", "atomi",
                  "mutex", "semafor", "semaphore"],
                 ["pamięci podręcznej", "pamieci podrecznej", "cache", "stara wartość",
                  "stara wartosc", "zerową wartość", "zerowa wartosc", "widoczn"],
             ]),
             solution=(
                 "Zapisy mogą zostać PRZESTAWIONE miejscami: KOMPILATOR (optymalizacja) i PROCESOR "
                 "(wykonanie poza kolejnością, bufor zapisu) nie mają obowiązku zachować kolejności, "
                 "bo pojedynczy wątek tego nie zauważa. `volatile` tego NIE naprawia: w C/C++ "
                 "oznacza tylko „nie trzymaj w rejestrze”, a nie ustanawia BARIERY PAMIĘCI ani "
                 "kolejności widoczności — nie jest to narzędzie synchronizacji. Potrzebna jest "
                 "ATOMOWA flaga ze znacznikiem ACQUIRE/RELEASE (albo MUTEX/SEMAFOR): zapis danych i "
                 "zapis flagi pod RELEASE, odczyt flagi pod ACQUIRE i dopiero potem odczyt danych. "
                 "Chodzi o WIDOCZNOŚĆ: bez bariery drugi wątek może zobaczyć nową flagę, a jeszcze "
                 "starą (zerową) wartość danych z PAMIĘCI PODRĘCZNEJ, bo nie ma gwarancji SPÓJNEGO "
                 "porządku. Dodatkowo `while not gotowe` bez atomowości to pętla bez gwarancji "
                 "postępu — kompilator może ją zamienić w nieskończoną."
             ),
             expect="Przestawienie przez kompilator/procesor; volatile nie daje bariery ani "
                    "widoczności; potrzebne atomic acquire/release lub mutex.")
]


def fill() -> None:
    register(_T)
