"""rx-sub-cenzura — Regex: cenzura słów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="rx-sub-cenzura", domain="regex", difficulty=2, lang="pl", title="Regex: cenzura słów",
         prompt=("Zamień pierwszeństwo: napisz w Pythonie funkcję `censor(text)`, która zamienia wybrane słowa "
                 "(np. `idiota`, `głupi` — niezależnie od wielkości liter) na gwiazdki tej samej długości. "
                 "Zwróć kod w ```python."),
         max_tokens=500, kind="code",
         test_code="""
def _test():
    assert censor('To idiota.') == 'To ******.'
    assert censor('To IDIOTA!') == 'To ******!'
    assert censor('IDIOTA i idiota.') == '****** i ******.'
    assert censor('Ile masz lat?') == 'Ile masz lat?'
    print('PASS')
_test()
""",
         solution="""import re

WZORCE = re.compile(r'idiota|głupi', re.IGNORECASE)


def censor(text):
    return WZORCE.sub(lambda m: '*' * len(m.group()), text)
""")
]


def fill() -> None:
    register(_T)
