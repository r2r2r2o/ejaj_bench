"""csv-v-bom-na-poczatku — CSV: pierwsza kolumna nie znajduje nagłówka (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='csv-v-bom-na-poczatku', domain='csv',
             difficulty=4,
             tags=[],
             title='CSV: pierwsza kolumna nie znajduje nagłówka (V)',
             prompt='Plik CSV wczytany w programie ma nagłówek pozornie poprawny, ale odwołanie do pierwszej kolumny nie działa. Podgląd w edytorze wygląda dobrze. Co jest w pliku i jak to sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['bom', 'byte order mark', 'feff', 'znacznik kolejnoś', 'znacznik kolejnos'],
                 ['niewidocz', 'ukryt', 'na początk', 'pierwsz'],
                 ['kodowani', 'utf-8', 'utf8', 'cp1250', 'windows-1250'],
                 ['strip', 'usuń', 'usun', 'obetnij', 'utf-8-sig'],
                 ['utf-8-sig', 'obciąć', 'obciac', 'hexdump', 'początkowe bajty', 'poczatkowe bajty'],
             ]),
             solution='Plik zaczyna się od BOM (Byte Order Mark, bajty EF BB BF) — znacznika kodowania UTF-8 wstawionego przez arkusz kalkulacyjny. Jest NIEWIDOCZNY w podglądzie, ale staje się pierwszym znakiem nazwy PIERWSZEJ kolumny, więc nazwa „id” w kodzie nie pasuje do „\\ufeffid”. Objaw: działa wszystko poza pierwszą kolumną, a czasem pierwsza wartość ma dziwny znak. Sprawdzenie: podejrzeć początkowe bajty pliku (hexdump) albo porównać długość nazwy z oczekiwaną. Naprawa po stronie czytnika: otwierać z kodowaniem utf-8-sig, które USUWA znacznik, albo obciąć go jawnie ze pierwszej nazwy. Po stronie zapisu: nie dodawać BOM, jeśli odbiorca go nie oczekuje.',
             expect='Plik zaczyna się od BOM (Byte Order Mark, bajty EF BB BF) — znacznika kodowania UTF-8 wstawionego przez arkusz kalkulacyjny.')
]


def fill() -> None:
    register(_T)
