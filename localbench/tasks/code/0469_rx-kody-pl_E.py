"""rx-kody-pl — Regex: wyciąganie kodu pocztowego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="rx-kody-pl", domain="regex", difficulty=2, lang="pl", title="Regex: wyciąganie kodu pocztowego",
         prompt=("Z tekstu wyciągnij polskie kody pocztowe w formacie `XX-XXX`. Napisz wzorzec i użyj go tak, "
                 "żeby wyciągał listę wszystkich kodów z tekstu (np. `re.findall`). Zdefiniuj funkcję `kody(text)` zwracającą tę listę. Zwróć kod python w ```python.\n\n"
                 "Tekst: `Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.`"),
         max_tokens=400, kind="code",
         test_code="""
def _test():
    assert callable(globals().get('kody')), 'wymagana funkcja kody(text)'
    assert kody('Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.') == ['15-001', '00-950']
    assert kody('Kody 12-345 i 90-001; kod błędny 12345.') == ['12-345', '90-001']
    assert kody('Brak kodów') == []
    print('PASS')
_test()
""",
         solution="""import re

RE = r"\\b\\d{2}-\\d{3}\\b"


def kody(text):
    return re.findall(RE, text)
""")
]


def fill() -> None:
    register(_T)
