"""rx-replace-format — Regex: zamiana formatu daty

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="rx-replace-format", domain="regex", difficulty=3, lang="pl", title="Regex: zamiana formatu daty",
         prompt=("Zamień w Pythonie wszystkie daty `DD.MM.RRRR` na `RRRR-MM-DD` za pomocą `re.sub` z grupami. "
                 "Zwróć funkcję `fix_dates(text)` w ```python."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert fix_dates('Start 05.03.2024, koniec 31.12.2026.') == 'Start 2024-03-05, koniec 2026-12-31.'
    assert fix_dates('Dnia 14.02.2031 i 01.01.2000!') == 'Dnia 2031-02-14 i 2000-01-01!'
    assert fix_dates('brak daty') == 'brak daty'
    print('PASS')
_test()
""",
         solution="""import re


def fix_dates(text):
    return re.sub(r'(\\d{2})\\.(\\d{2})\\.(\\d{4})', r'\\3-\\2-\\1', text)
""")
]


def fill() -> None:
    register(_T)
