"""kod-fizzbuzz — FizzBuzz z wieloma dzielnikami

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-fizzbuzz", domain="kod", difficulty=1, lang="pl",
        title="FizzBuzz z wieloma dzielnikami",
        prompt=(
            "Napisz funkcję `fizzbuzz(n)` zwracającą listę stringów dla 1..n: 'Fizz' (÷3), 'Buzz' (÷5), "
            "'FizzBuzz' (÷15), w innym wypadku liczba jako string.\n" + PY_ONLY
        ),
        max_tokens=700, kind="code",
        test_code="""
def _test():
    assert fizzbuzz(15) == ['1','2','Fizz','4','Buzz','Fizz','7','8','Fizz','Buzz','11','Fizz','13','14','FizzBuzz'], fizzbuzz(15)
    assert fizzbuzz(0) == [] and fizzbuzz(1) == ['1']
    print('PASS')

_test()
""",
        solution="""
def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append('FizzBuzz')
        elif i % 3 == 0:
            out.append('Fizz')
        elif i % 5 == 0:
            out.append('Buzz')
        else:
            out.append(str(i))
    return out
""",
        expect="lista 1..15",
    )
]


def fill() -> None:
    register(_T)
