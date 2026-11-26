"""json-h-pointer — JSON Pointer i escapowanie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-h-pointer", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON Pointer i escapowanie",
             prompt=(
                 "Wskaż, co zwróci odwołanie do dokumentu `{\"a/b\": 1, \"m~n\": 2, \"c\": {\"d\": 3}}` "
                 "ścieżką prowadzącą do klucza zawierającego ukośnik, a potem do klucza z tyldą. "
                 "Wyjaśnij regułę zapisu i powiedz, czego NIE wolno pomylić z tą notacją."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["a~1b", "~1", "escape"],
                 ["~0", "~0n", "tyld"],
                 ["odwrotna kolejno", "najpierw ~1", "~1 przed ~0", "kolejność"],
                 ["jsonpath", "xpath", "kropk"],
             ]),
             solution=(
                 "Klucz zawierający ukośnik zapisujemy z escapowaniem: `a/b` → `a~1b`, więc "
                 "wskaźnik `/a~1b` zwraca 1. Tyldę escapuje się jako `~0` (klucz `m~n` → `m~0n`, "
                 "wskaźnik `/m~0n` zwraca 2). Kolejność ma znaczenie: NAJPIERW zamieniamy `~` na "
                 "`~0`, a potem `/` na `~1`, bo odwrotna kolejność zepsułaby wynik. Tego zapisu "
                 "nie wolno mylić z JSONPath ani XPath — Pointer jest zwykłą ścieżką z ukośnikami, "
                 "bez kropkowej notacji i bez filtrów."
             ),
             expect="~1 dla ukośnika, ~0 dla tyldy, najpierw ~0 potem ~1; to nie JSONPath.")
]


def fill() -> None:
    register(_T)
