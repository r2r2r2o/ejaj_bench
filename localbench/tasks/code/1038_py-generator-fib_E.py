"""py-generator-fib — Python: generator

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import itertools

_T: list[Task] = [
    Task(key="py-generator-fib", domain="python", kind="code", difficulty=2,
             title="Python: generator",
             prompt=("Napisz generator `fib()`, który nieskończenie zwraca kolejne liczby Fibonacciego "
                     "zaczynając od 0, 1, 1, 2, ... Użyj `yield`. Zwróć kod w ```python."),
             max_tokens=400,
             # F0413: sama 8-elementowa próbka przepuszczała skończoną listę.
             # isinstance() odpada — przez RPC rodzic widzi proxy, nie generator;
             # interfejs iteratora sprawdza next(), a wytrwałość dłuższy prefiks.
             test_code='''import itertools
# interfejs iteratora: zwrócona lista nie ma next() i sypie się tutaj
assert next(fib()) == 0
assert list(itertools.islice(fib(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
# 20 próbek nie dowodzi nieskończoności — sprawdza dłuższy prefiks
assert list(itertools.islice(fib(), 20)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181]
print("PASS")''',
             solution='''def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b''')
]


def fill() -> None:
    register(_T)
