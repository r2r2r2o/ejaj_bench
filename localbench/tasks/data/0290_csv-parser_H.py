"""csv-parser — CSV: wielolinijkowe pola w cudzysłowach

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import io

_T: list[Task] = [
    Task(
        key="csv-parser", domain="csv", difficulty=3, lang="pl", tags=["edge"],
        title="CSV: wielolinijkowe pola w cudzysłowach",
        prompt=(
            "Napisz `parsuj_csv(tekst)`, które zamienia CAŁY tekst CSV na listę wierszy (lista list "
            "pól). Pole w cudzysłowie może zawierać przecinek ORAZ znak nowej linii — taki wiersz "
            "zajmuje kilka linii tekstu i musi zostać scalony w jeden rekord. Podwójny cudzysłów "
            "w polu zapisuje się jako dwa znaki.\n"
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=900, kind="code",
        test_code="""\
def _test():
    q = chr(34)
    nl = chr(10)
    # drugi rekord rozciaga sie na dwie linie tekstu: pole 'z<NL>w"v' jest w cudzyslowach
    txt = 'a,b,c' + nl + q + 'x,y' + q + ',' + q + 'z' + nl + 'w' + q + q + 'v' + q
    wynik = parsuj_csv(txt)
    assert wynik == [['a', 'b', 'c'], ['x,y', 'z' + nl + 'w' + q + 'v']], wynik
    assert parsuj_csv('') == []
    assert parsuj_csv(nl) == []
    assert parsuj_csv(q + q) == [['']]
    assert parsuj_csv('a,b' + chr(13) + nl + 'c,d' + chr(13) + nl) == [['a', 'b'], ['c', 'd']]
    assert parsuj_csv(q + 'x' + chr(13) + nl + 'y' + q) == [['x' + chr(13) + nl + 'y']]
    print('PASS')

_test()
""",
        solution="""\
def parsuj_csv(tekst):
    import csv
    import io
    return [wiersz for wiersz in csv.reader(io.StringIO(tekst, newline='')) if wiersz]
""",
        expect="pola wielolinijkowe scalane w jeden rekord",
    )
]


def fill() -> None:
    register(_T)
