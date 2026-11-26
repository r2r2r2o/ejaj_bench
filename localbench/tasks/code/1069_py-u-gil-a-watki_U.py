"""py-u-gil-a-watki — Python: wątki nie przyspieszają obliczeń (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='py-u-gil-a-watki', domain='python',
             difficulty=5,
             tags=[],
             title='Python: wątki nie przyspieszają obliczeń (U)',
             prompt='Program liczący w pętli (CPython ze standardowym GIL-em) uruchomiony w wielu wątkach działa tyle samo co w jednym. Co jest przyczyną i jakie są dwie drogi wyjścia?',
             max_tokens=1100,
             evaluator=must_have([
                 ['gil', 'global interpreter lock', 'blokad interpretera'],
                 ['proces', 'multiprocessing', 'wielu procesów', 'wielu procesow'],
                 ['cpu', 'obliczeni', 'obliczen'],
                 ['i/o', 'wejścia', 'wejscia', 'czekani', 'sieciow'],
                 # F0415: prompt pyta o DWIE drogi wyjścia — sama zamiana na procesy
                 # to jedna; druga (kod natywny zwalniający GIL) musi być nazwana.
                 ['numpy', 'bibliotek', 'rozszerzen', 'cython', 'natyw', 'zwalnia gil',
                  'zwalniają gil', 'zwalniaja gil'],
             ]),
             solution='Przyczyną jest GIL (Global Interpreter Lock): zakładamy CPython ze standardowym GIL-em, bo build free-threaded (od wersji 3.13) tej blokady nie ma. Jeden wątek naraz wykonuje kod Pythona, więc praca OBLICZENIOWA (CPU) nie przyspiesza. Wątki pomagają tylko przy operacjach WEJŚCIA/WYJŚCIA (I/O) — tam wątek czekający zwalnia GIL i inne mogą działać. Dwie drogi wyjścia: (1) PROCESY zamiast wątków (multiprocessing), z osobnym interpreterem i pamięcią dla każdego; (2) przenieść ciężką pętlę do biblioteki w C (numpy) albo innego języka, która zwalnia GIL. Wybór zależy od charakteru pracy: I/O — wątki lub asynchroniczność, CPU — procesy. Dodatkowy koszt procesów to serializacja danych między nimi.')
]


def fill() -> None:
    register(_T)
