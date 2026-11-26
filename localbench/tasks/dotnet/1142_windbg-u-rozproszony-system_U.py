"""windbg-u-rozproszony-system — WinDbg: awarie w systemie wielu usług

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-u-rozproszony-system", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: awarie w systemie wielu usług",
             prompt=(
                 "Kilka usług działa razem i jedna z nich się przewraca, ale nie wiadomo która "
                 "pierwsza. Opisz, jak zorganizować diagnozowanie takiego systemu, żeby odpowiedź "
                 "była możliwa."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["korelacj", "identyfikator", "znacznik", "trace", "ślad", "slad"],
                 ["czas", "zegar", "synchroniz", "kolejnośc", "kolejnosc", "porownan"],
                 ["zrzut", "dump", "log", "dziennik", "metryk", "zbiorcz"],
                 ["centraln", "wspóln", "wspoln", "agregacj", "jedn miejsc", "przekazywan"],
                 ["scenariusz", "powtarzaln", "odtworzen", "hipotez", "weryfikacj", "dowod"],
             ]),
             solution=(
                 "Podstawa: wspólny IDENTYFIKATOR KORELACJI przekazywany między usługami i "
                 "ZAPISYWANY w każdym LOG-u/ŚLADZIE, zsynchronizowany CZAS i ZEGARY, żeby dało się "
                 "ustalić KOLEJNOŚĆ zdarzeń. Wszystkie ZRZUTY, LOGI i METRYKI mają trafiać do "
                 "CENTRALNEGO, WSPÓLNEGO miejsca z JEDNYM formatem — inaczej każda usługa mówi "
                 "własnym językiem. Metoda: najpierw ustalić PORÓWNANIEM czasów, która usługa "
                 "zawiodła pierwsza, potem zabrać ZRZUT tej usługi i analizować stan, a hipotezy "
                 "WERYFIKOWAĆ dowodami, nie przeczuciem. Do tego POWTARZALNY SCENARIUSZ: jeśli da "
                 "się ODTWORZYĆ warunki, diagnoza przestaje być zgadywaniem. Wniosek: w systemie "
                 "wielu usług kolejność zdarzeń jest cenniejsza niż jakikolwiek pojedynczy zrzut."
             ),
             expect="Korelacja i zsynchronizowany czas, centralne logi i zrzuty, ustalenie pierwszej awarii, powtarzalny scenariusz.")
]


def fill() -> None:
    register(_T)
