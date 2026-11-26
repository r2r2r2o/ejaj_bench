"""js-h-klucze-obiektu — JavaScript: kolejność kluczy w obiekcie nie jest taka, jak zapisano

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="js-h-klucze-obiektu", domain="javascript", difficulty=3,
             tags=["edge", "statyczna"],
             title="JavaScript: kolejność kluczy w obiekcie nie jest taka, jak zapisano",
             prompt=(
                 "Zbudowałeś obiekt, wpisując identyfikatory po kolei, a przy odczycie dostałeś "
                 "je w innym porządku — nazwy pól zachowują się inaczej. Wyjaśnij regułę "
                 "porządkowania i wskaż strukturę, która dla każdego wpisu zachowa kolejność "
                 "dodawania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["indeks", "całkowit", "calkowit", "numeryczn", "liczb", "rosnąc", "rosnac"],
                 ["wstawien", "wstawiania", "kolejność dodania", "kolejnosc dodania", "wpisania"],
                 ["map", "mapa", "kolekcj", "struktur", "tablic"],
                 ["tekst", "napis", "string", "symbol", "nieindeks", "nie-indeks"],
             ]),
             solution=(
                 "W zwykłym obiekcie klucze będące CAŁKOWITYMI INDEKSAMI są zawsze zwracane w "
                 "kolejności ROSNĄCEJ numerycznie, niezależnie od kolejności WPISANIA. Dopiero "
                 "pozostałe klucze TEKSTOWE (i symbole) idą w kolejności WSTAWIENIA. Dlatego "
                 "obiekt nie nadaje się na uporządkowaną kolekcję liczbowych identyfikatorów. "
                 "Struktura, która zachowuje kolejność wstawiania dla wszystkich kluczy, to "
                 "MAPA (albo tablica par, jeśli klucze się powtarzają) — obiekt traktujemy jako "
                 "zbiór nazwanych pól, nie jako kolekcję."
             ),
             expect="Klucze-indeksy rosnąco, tekstowe w kolejności wstawienia; Map zachowuje kolejność.")
]


def fill() -> None:
    register(_T)
