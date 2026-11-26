"""crypto-mod-inv-kod — Kryptografia: odwrotność modularna (rozszerzony Euklides)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="crypto-mod-inv-kod", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: odwrotność modularna (rozszerzony Euklides)",
         prompt=("Napisz `modinv(a, m)`, która zwraca odwrotność a modulo m (0 ≤ x < m) lub `None`, gdy nie "
                 "istnieje. Nie używaj `pow(a, -1, m)`. Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert modinv(3, 40) == 27
    assert modinv(7, 120) == 103
    assert modinv(17, 3120) == 2753
    assert modinv(6, 9) is None
    assert modinv(2, 7) == 4
    print('PASS')

_test()
""",
         solution="""
def modinv(a, m):
    g, x, _ = _egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y
""")
]


def fill() -> None:
    register(_T)
