"""rest-u-paginacja-kursor — REST: paginacja kursorowa a offset (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-u-paginacja-kursor", domain="rest", difficulty=5, tags=["statyczna"],
             title="REST: paginacja kursorowa a offset (ultra hard)",
             prompt=(
                 "Endpoint zwraca 20 elementów na stronę. Podczas przeglądania "
                 "użytkownik dodaje nowy rekord na początku listy.\n"
                 "a) Co się stanie z paginacją `?page=2&size=20`?\n"
                 "b) Jak nazywa się ten problem?\n"
                 "c) Jak paginacja kursorowa to rozwiązuje?\n"
                 "d) Jakie ma ograniczenia?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["duplikat", "powtórz", "powtorz", "przesunięci", "przesunieci"],
                 ["offset", "przesunięci", "przesunieci"],
                 ["kursor", "cursor", "opaque"],
                 ["stabiln", "porządk", "porzadk", "sortowani", "unikaln"],
                 ["nie można", "nie mozna", "skok", "losow"],
                 ["brak", "nie da się", "nie da sie", "ogranicz"],
             ]),
             solution=(
                 'a) Wszystko przesuwa się o 1: element z końca strony 1 trafia na '
                 'początek strony 2 — użytkownik widzi go dwa razy (albo pomija inny).\n'
                 'b) To „offset drift” / problem przesunięcia (page drift) — wynik '
                 'niestabilnej paginacji opartej na offsecie.\n'
                 'c) Kursor wskazuje ostatni widziany element (np. id lub parę '
                 '(data, id)), więc kolejna strona zaczyna się od niego — bez zależności '
                 'od pozycji.\n'
                 'd) Ograniczenia: nie da się przeskoczyć do dowolnej strony (skok), '
                 'kursor wymaga stabilnego porządku (unikalnego klucza), a zmiana '
                 'sortowania unieważnia kursor.'
             ),
             expect="Duplikaty przez przesunięcie offsetu; kursor = ostatni element; brak skoku stron.")
]


def fill() -> None:
    register(_T)
