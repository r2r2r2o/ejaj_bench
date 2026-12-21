# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-wyjatek
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""debug-wyjatek — Naprawa wyjątku w kodzie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="debug-wyjatek", domain="debug", level=2, lang="pl",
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
    assert full_name('', '') == ''
    assert full_name('  Ala  ', '\\t ') == 'Ala'
    assert full_name(' \\t', ' Nowak-Kot ') == 'Nowak-Kot'
    assert full_name(' Anna Maria ', ' van der Meer ') == 'Anna Maria van der Meer'
    print('PASS')

_test()
""",
        solution="""
def full_name(first, last):
    first = (first or '').strip()
    last = (last or '').strip()
    return ' '.join(part for part in (first, last) if part)
""",
        expect="""
def full_name(first, last):
    first = (first or '').strip()
    last = (last or '').strip()
    return ' '.join(part for part in (first, last) if part)
""",
    )
]


def fill() -> None:
    register(_T)
