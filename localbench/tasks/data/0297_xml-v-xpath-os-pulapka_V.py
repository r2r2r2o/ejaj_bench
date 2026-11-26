"""xml-v-xpath-os-pulapka — XML: XPath i pułapka `//` (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-v-xpath-os-pulapka", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: XPath i pułapka `//` (very hard)",
             prompt=(
                 "Masz dokument z zagnieżdżonymi sekcjami: `<doc><sec><sec><item/></sec>"
                 "</sec></doc>`.\n"
                 "a) Ile węzłów zwróci `//item`?\n"
                 "b) Czym różni się `//item` od `/doc/sec/sec/item`?\n"
                 "c) Dlaczego `//` jest kosztowne i kiedy jest konieczne?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["1", "jeden", "jednego"],
                 ["descendant", "potomek", "dowolnym poziomie", "gdziekolwiek"],
                 ["bezwzględn", "bezwzgledn", "dokładn", "dokladn", "od korzenia"],
                 ["skan", "cał", "cal", "koszt", "wolniejsz"],
                 ["nieznan", "nie wiadomo", "głębokoś", "glebokos", "struktur"],
             ]),
             solution=(
                 'a) Jeden — jest tylko jedno `item`.\n'
                 'b) `//item` to skrót od `/descendant-or-self::node()/child::item` — '
                 'szuka na DOWOLNYM poziomie; `/doc/sec/sec/item` to ścieżka bezwzględna '
                 'od korzenia, wymaga dokładnie tej struktury.\n'
                 'c) `//` musi przejść całe drzewo (skan), więc jest wolniejsze i nie '
                 'korzysta z indeksów; jest konieczne, gdy nie znasz głębokości albo '
                 'struktura jest zmienna.'
             ),
             expect="1 węzeł; // = dowolny poziom (kosztowny skan), ścieżka absolutna = dokładna.")
]


def fill() -> None:
    register(_T)
