"""crypto-cezar-kod — Kryptografia: implementacja szyfru Cezara

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="crypto-cezar-kod", domain="kryptografia", difficulty=2, lang="pl",
         title="Kryptografia: implementacja szyfru Cezara",
         prompt=("Napisz funkcję `caesar(text, k)`, która przesuwa litery a–z i A–Z o k pozycji (mod 26), "
                 "zachowuje wielkość liter, a pozostałe znaki (w tym litery spoza ASCII, np. Ł) "
                 "zostawia bez zmian. Zwróć funkcję w bloku ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert caesar('ABC', 3) == 'DEF'
    assert caesar('xyz', 3) == 'abc'
    assert caesar('Hello, World!', 13) == 'Uryyb, Jbeyq!'
    assert caesar('KOMPUTER', 3) == 'NRPSXWHU'
    assert caesar('abc', -1) == 'zab'
    assert caesar('', 5) == ''
    # F0463: litery spoza ASCII zostają (isalpha() by je przesunęło).
    assert caesar('\\u0141\\u00d3\\u0179', 5) == '\\u0141\\u00d3\\u0179'
    assert caesar('A\\u0141B', 1) == 'B\\u0141C'
    print('PASS')

_test()
""",
         solution="""
def caesar(text, k):
    out = []
    for ch in text:
        # F0463: jawne zakresy ASCII — isalpha() łapie też np. Ł.
        if 'a' <= ch <= 'z':
            out.append(chr((ord(ch) - ord('a') + k) % 26 + ord('a')))
        elif 'A' <= ch <= 'Z':
            out.append(chr((ord(ch) - ord('A') + k) % 26 + ord('A')))
        else:
            out.append(ch)
    return ''.join(out)
""")
]


def fill() -> None:
    register(_T)
