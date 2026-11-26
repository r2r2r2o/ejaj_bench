"""logika-bitowe — Logika bitowa (implementacja)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="logika-bitowe", domain="logika", difficulty=2, tags=["code"],
        python_forbid_names=["bin", "bit_count"],
        title="Logika bitowa (implementacja)",
        prompt=(
            "Napisz `count_bits(n)` zwracające liczbę jedynek w binarnej reprezentacji liczby całkowitej "
            "nieujemnej, bez wbudowanych funkcji typu `bin`/`bit_count`. Zwróć tylko kod w ```python."
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert count_bits(0) == 0
    assert count_bits(1) == 1
    assert count_bits(7) == 3
    assert count_bits(255) == 8
    assert count_bits(2**20) == 1
    print('PASS')

_test()
""",
        solution="""
def count_bits(n):
    c = 0
    while n:
        c += n & 1
        n >>= 1
    return c
""",
        expect="7 -> 3, 255 -> 8",
    )
]


def fill() -> None:
    register(_T)
