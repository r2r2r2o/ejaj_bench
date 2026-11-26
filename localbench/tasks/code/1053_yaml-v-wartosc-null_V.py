"""yaml-v-wartosc-null — YAML: pusto, null i tylda (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-wartosc-null", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: pusto, null i tylda (very hard)",
             prompt=(
                 "W pliku widzisz `klucz:` bez wartości, gdzie indziej `klucz: null` i `klucz: ~`. "
                 "Czy te trzy przypadki znaczą to samo? Jak odróżnić nieobecność od wartości "
                 "zerowej długości?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['równoważne', 'rownowazne', 'równoważn', 'rownowazn', 'identyczne znaczenie', 'wszystkie trzy zapisy'],
                 ['wartość pusta', 'wartosc pusta', 'none', 'nil', 'nullem'],
                 ['nieobecny w mapie', 'nie ma go w mapie', 'klucza nie ma', 'nie istnieje w mapie', 'nie należy', 'nie nalezy'],
                 ['pusty napis', 'pustym napisem', 'zerowej długości', 'zerowej dlugosci', 'pusty łańcuch'],
                 ['składnia `in`', 'operator in', 'klucz in ', 'get(', 'sprawdzać obecność', 'sprawdzac obecnosc', '" in mapa', "' in mapa", 'obecność badaj', 'obecnosc badaj'],
             ]),
             solution=(
                 "`klucz:` (bez wartości), `klucz: null` i `klucz: ~` są równoważne — to wartość pusta "
                 "(w Pythonie `None`). Natomiast nieobecny w mapie klucz to inna sytuacja niż klucz z "
                 "wartością pustą: pierwsza oznacza, że klucza nie ma w mapie, druga, że jest, ale pusty. "
                 "Trzecia możliwość to pusty napis (`''` albo `\"\"`), czyli inaczej pusty łańcuch, który nie jest "
                 "nullem. Dlatego w kodzie sprawdzaj `klucz in mapa` (albo `get` z sensownym "
                 "domyślnym), a nie samo `if wartosc`."
             ),
             expect="klucz:, null i ~ to None; brak klucza ≠ null ≠ pusty string.")
]


def fill() -> None:
    register(_T)
