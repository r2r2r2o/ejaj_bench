"""csv-h-bom-utf8 — CSV: BOM w pierwszej kolumnie (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-h-bom-utf8", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: BOM w pierwszej kolumnie (hard)",
             prompt=(
                 "Plik CSV zapisany w Excelu otwiera się w Twoim skrypcie, ale pierwsza kolumna "
                 "nazywa się inaczej niż w nagłówku kodu i żadne `df['id']` nie działa. "
                 "Podaj przyczynę, mechanizm i poprawkę."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["bom", "byte order mark", "feff"],
                 ["pierwsz", "nagłówek", "naglowek", "pierwszej kolumn"],
                 ["utf-8-sig", "utf8-sig", "utf-8 sig", "encoding"],
                 ["niewidocz", "ukryty", "nie drukuje", "zero width", "nie widac", "nie widać"],
             ]),
             solution=(
                 "W pliku jest BOM (Byte Order Mark, U+FEFF) dopisany przez Excela. Przy czytaniu "
                 "jako `utf-8` znak zostaje w nazwie pierwszej kolumny — wygląda jak `id`, ale "
                 "to `\\ufeffid`, więc dopasowanie nie działa. Poprawka: czytać z `encoding='utf-8-sig'`, "
                 "albo usunąć BOM po wczytaniu. To znak niewidoczny, dlatego błąd jest mylący."
             ),
             expect="BOM doklejony do nazwy pierwszej kolumny; leczy to encoding='utf-8-sig'.")
]


def fill() -> None:
    register(_T)
