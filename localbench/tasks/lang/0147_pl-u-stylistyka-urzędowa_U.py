"""pl-u-stylistyka-urzędowa — Polski: odżargonowienie tekstu urzędowego (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-u-stylistyka-urzędowa", domain="polski", difficulty=5, tags=["statyczna"],
             title="Polski: odżargonowienie tekstu urzędowego (ultra hard)",
             prompt=(
                 'Przepisz na język zrozumiały: „W związku z zaistnieniem okoliczności uniemożliwiających realizację przedmiotu umowy, niniejszym informujemy o konieczności dokonania stosownych czynności”. Wskaż, co usuwasz.'
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['nominalizacj', 'rzeczownikow', 'odczasownikow'],
                 ['imiesłow', 'imieslow'],
                 ['niniejszym', 'w związku z', 'formuł'],
                 ['konkret', 'krótko', 'wprost'],
                 ['rozbudowan', 'zbyt długie'],
             ]),
             solution=(
                 "Wersja: „Ponieważ nie możemy wykonać umowy, musimy podjąć określone kroki”. "
                 "Usuwamy: NOMINALIZACJE (rzeczowniki odczasownikowe zamiast CZASOWNIKÓW), "
                 "IMIESŁOWY (`zaistnieniem`, `uniemożliwiających`), które rozbijają zdanie, oraz "
                 "formuły (`w związku z`, `NINIEJSZYM`, `stosownych czynności`). Tekst jest ZBYT "
                 "DŁUGI i ROZBUDOWANY, bo piętrzy konstrukcje zamiast powiedzieć WPROST. "
                 "Przepisanie: jedna CZYNNOŚĆ = jedno ORZECZENIE, krótko i KONKRETNIE."
             ),
             expect="Usuń nominalizacje, imiesłowy i formuły (niniejszym, w związku z); pisz krótko i wprost.")
]


def fill() -> None:
    register(_T)
