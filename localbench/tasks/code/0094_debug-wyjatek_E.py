"""debug-wyjatek — Naprawa wyjątku w kodzie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="debug-wyjatek", domain="debug", difficulty=2, lang="pl",
        title="Naprawa wyjątku w kodzie",
        prompt=(
            "Poniższa funkcja ma zwracać `imię + ' ' + nazwisko` (z pasków), ale rzuca TypeError dla None. "
            "Napraw ją tak, by dla brakującego nazwiska zwracała samo imię, a dla obu pustych `''`. "
            "Zwróć całą funkcję w bloku ```python.\n\n"
            "```python\n"
            "def full_name(first, last):\n"
            "    return first.strip() + ' ' + last.strip()\n"
            "```"
        ),
        max_tokens=600, kind="code",
        test_code="""
def _test():
    assert full_name('Ala', 'Kot') == 'Ala Kot'
    assert full_name(' Ala ', ' Kot ') == 'Ala Kot'
    assert full_name('Ala', None) == 'Ala'
    assert full_name(None, 'Kot') == 'Kot'
    assert full_name(None, None) == ''
    print('PASS')

_test()
""",
        solution="""
def full_name(first, last):
    first = (first or '').strip()
    last = (last or '').strip()
    return ' '.join(part for part in (first, last) if part)
""",
        expect="obsługa None",
    )
]


def fill() -> None:
    register(_T)
