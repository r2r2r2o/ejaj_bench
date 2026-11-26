"""py-listy-skladane — Python: list comprehension (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-listy-skladane", domain="python", kind="code", difficulty=1,
             title="Python: list comprehension (banalne)",
             prompt=("Napisz funkcję `kwadraty(n)`, która zwraca listę kwadratów liczb 1..n. "
                     "Dla n=4 wynik to `[1, 4, 9, 16]`. Zwróć kod w ```python."),
             max_tokens=300,
             test_code='''assert kwadraty(4) == [1, 4, 9, 16], kwadraty(4)
assert kwadraty(1) == [1]
assert kwadraty(0) == []
print("PASS")''',
             solution='''def kwadraty(n):
    return [i * i for i in range(1, n + 1)]''')
]


def fill() -> None:
    register(_T)
