"""py-pulapka-plytka-kopia — Pułapka Python: płytka kopia

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-pulapka-plytka-kopia", domain="python", kind="code", difficulty=3,
             tags=["edge"],
             title="Pułapka Python: płytka kopia",
             # F0412: ćwiczenie ograniczone do komórek skalarnych (macierz liczb) —
             # kopia wierszy nie uniezależnia zagnieżdżonych komórek-list.
             prompt=("Napisz funkcję `gleboka(macierz)`, która zwraca **niezależną** kopię macierzy liczb "
                     "(listy list liczb), tak żeby zmiana kopii nie zmieniała oryginału. "
                     "`list(macierz)` NIE wystarczy. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''orig = [[1, 2], [3, 4]]
kopia = gleboka(orig)
kopia[0][0] = 99
assert orig[0][0] == 1, "to była płytka kopia!"
assert kopia == [[99, 2], [3, 4]]
# wejście żyje w dziecku: funkcja nie może mutować argumentu
chowane = _rpc_keep_list([[1, 2], [3, 4]])
wynik = gleboka(chowane)
assert wynik == [[1, 2], [3, 4]]
assert list(chowane) == [[1, 2], [3, 4]]
print("PASS")''',
             solution='''def gleboka(macierz):
    return [list(wiersz) for wiersz in macierz]''')
]


def fill() -> None:
    register(_T)
