"""py-dekorator-czas — Python: dekorator

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-dekorator-czas", domain="python", kind="code", difficulty=3,
             title="Python: dekorator",
             prompt=("Napisz dekorator `licz_wywolania`, który zlicza wywołania funkcji i udostępnia "
                     "licznik jako atrybut `f.wywolania`. Zwróć kod w ```python."),
             max_tokens=450,
             test_code='''from functools import wraps

@licz_wywolania
def f(x):
    return x * 2

f(1); f(2); f(3)
assert f.wywolania == 3, f.wywolania
assert f(4) == 8
assert f.wywolania == 4
print("PASS")''',
             solution='''from functools import wraps


def licz_wywolania(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.wywolania += 1
        return func(*args, **kwargs)
    wrapper.wywolania = 0
    return wrapper''')
]


def fill() -> None:
    register(_T)
