"""csv-v-zaokraglanie-pieniedzy — CSV: sumy pieniędzy po imporcie (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-v-zaokraglanie-pieniedzy", domain="csv", difficulty=4, tags=["statyczna"],
             title="CSV: sumy pieniędzy po imporcie (very hard)",
             prompt=(
                 "Po imporcie CSV suma kolumny `kwota` w arkuszu różni się od sumy w bazie o kilka "
                 "groszy. Kwoty w CSV są w formacie `1 234,56`. Co poszło nie tak i jak to "
                 "rozwiązać poprawnie?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["float", "binary", "zmiennoprzecink", "ieee"],
                 ["decimal", "dziesiętn", "dziesietn"],
                 ["grosz", "cent", "najmniejszej jednostce", "integer", "liczb całkowit", "liczb calkowit"],
                 ["przecinek dziesiętny", "sep=", "tysiąc", "tysiac", "spacj", "spacja"],
                 ["zaokrągl", "zaokragl", "round", "bankier"],
             ]),
             solution=(
                 "Suma w float nie jest dokładna, bo liczby binarne nie reprezentują 0,01 — "
                 "błędy się kumulują i wychodzi różnica w groszach. Do pieniędzy używa się "
                 "`Decimal` albo liczb całkowitych w groszach. Przy imporcie trzeba też poprawnie "
                 "sparsować format: przecinek dziesiętny, spacja jako separator tysięcy. "
                 "Zaokrąglanie robić jawnie (ROUND_HALF_UP albo bankierskie), a nie zostawiać floatowi."
             ),
             expect="Float gubi grosze; Decimal lub grosze jako int + jawny parsing formatu.")
]


def fill() -> None:
    register(_T)
