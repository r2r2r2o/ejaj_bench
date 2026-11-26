"""json-h-precyzja-liczb — JSON: duże liczby całkowite

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-h-precyzja-liczb", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON: duże liczby całkowite",
             prompt=(
                 "W dokumencie jest identyfikator 9007199254740993. Opisz, co się z nim stanie po "
                 "wczytaniu tam, gdzie liczby trzymane są jako wartości zmiennoprzecinkowe, i jak "
                 "temu zapobiec."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["2^53", "2**53", "9007199254740992", "poza zakresem bezpieczn"],
                 ["zaokrągl", "utrac", "zmieni ostatnią cyfrę", "zginie"],
                 ["napisu", "string", "tekst"],
                 ["bigint", "decimal", "bignumber", "parse_float"],
             ]),
             solution=(
                 "Liczba całkowita ponad 2^53 nie mieści się dokładnie w typie double, więc "
                 "9007199254740993 zostanie zaokrąglona do 9007199254740992 — ginie ostatnia "
                 "cyfra. To cicha utrata danych: parser nie zgłasza błędu. Ratunek: trzymać "
                 "identyfikatory jako napis (string) po obu stronach kontraktu albo użyć typu "
                 "dowolnej precyzji (BigInt, decimal, a w Pythonie parse_float i parse_int z "
                 "Decimal)."
             ),
             expect="Ponad 2^53 precyzja ginie; identyfikatory trzymać jako string.")
]


def fill() -> None:
    register(_T)
