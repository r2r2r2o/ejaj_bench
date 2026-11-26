"""js-v-wspoldzielony-stan-serwera — JavaScript: dane użytkownika wyciekają między żądaniami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-v-wspoldzielony-stan-serwera", domain="javascript", difficulty=4,
             tags=["statyczna"],
             title="JavaScript: dane użytkownika wyciekają między żądaniami",
             prompt=(
                 "Po uruchomieniu drugiego procesu użytkownicy zaczęli widzieć cudze dane, a "
                 "przy pojedynczym procesie problem nie występował. Wyjaśnij dwie różne "
                 "przyczyny i jak je usunąć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["stan", "zmienn", "globaln", "moduł", "modul", "współdzielon", "wspoldzielon"],
                 ["współbieżn", "wspolbiezn", "równoległ", "rownolegl", "przeplot", "asynchroniczn", "await"],
                 ["instancj", "proces", "klast", "wiele maszyn", "kilka serwerów", "kilka serwerow"],
                 ["sesj", "pamięc", "pamiec", "magazyn", "zewnętrzn", "zewnetrzn", "klucz"],
             ]),
             solution=(
                 "Dwie przyczyny, obie o WSPÓŁDZIELONYM STANIE. (1) Na jednej instancji problem "
                 "ukryty: moduł trzyma stan w zmiennej na poziomie modułu i między "
                 "PRZEPLOTAMI asynchronicznych operacji ten sam obiekt obsługuje inne żądanie — "
                 "stan użytkownika A trafia do odpowiedzi dla B. Rozwiązanie: stan żądania "
                 "przekazywać jawnie parametrami, a nie przez zmienną modułu. (2) Po dodaniu "
                 "INSTANCJI dochodzi drugi objaw: stan w pamięci jednego procesu nie jest "
                 "widoczny w drugim, a równoważenie ruchu sprawia, że żądanie trafia to tu, to "
                 "tam. Sesję i stan współdzielony trzeba przenieść do ZEWNĘTRZNEGO magazynu "
                 "(baza, magazyn klucz-wartość) albo zapewnić przyklejanie do instancji, jeśli "
                 "jest akceptowalne. Brak tego drugiego to klasyczny błąd skalowania w górę."
             ),
             expect="Stan w module i przeploty async oraz stan w pamięci procesu przy wielu instancjach; magazyn zewnętrzny.")
]


def fill() -> None:
    register(_T)
