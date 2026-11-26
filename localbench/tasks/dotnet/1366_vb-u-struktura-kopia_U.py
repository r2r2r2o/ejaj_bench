"""vb-u-struktura-kopia — VB.NET: struktura przekazana do metody

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-u-struktura-kopia", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: struktura przekazana do metody",
             prompt=(
                 "Struktura z polem publicznym jest przekazywana do metody, a zmiana pola w metodzie "
                 "nie jest widoczna na zewnątrz. Wyjaśnij i podaj dwie poprawki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["typ wartościow", "value type", "kopiowan"],
                 ["byval", "kopia"],
                 ["byref", "referencj"],
                 ["immutable", "niemutowaln"],
                 ["klasa", "typ referencyjn"],
                 ["boxing", "opakowan", "konwersj"],
             ]),
             solution='Struktura jest TYPEM WARTOŚCIOWYM (VALUE TYPE), więc domyślne `ByVal` przekazuje KOPIĘ — metoda modyfikuje własną kopię, a oryginał zostaje bez zmian. Poprawka pierwsza (najprostsza): `ByRef`, wtedy metoda dostaje REFERENCJĘ do oryginału. Poprawka druga (lepsza projektowo): uczynić strukturę NIEMUTOWALNĄ (immutable) i zwracać nową wartość z metody, a przy potrzebie współdzielenia stanu użyć KLASY (typ referencyjny). Osobna pułapka: struktura w kolekcji niebędącej tablicą ulega BOXINGOWI, więc modyfikacja przez interfejs działa na opakowaniu.',
             expect="ByVal kopiuje strukturę; ByRef albo niemutowalna struktura lub klasa.")
]


def fill() -> None:
    register(_T)
