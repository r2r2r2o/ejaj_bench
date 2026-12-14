# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-replace-format
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""rx-replace-format — Regex: zamiana formatu daty

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="rx-replace-format", domain="regex", level=3, lang="pl", title="Regex: zamiana formatu daty",
         prompt=("Zamień w Pythonie wszystkie daty `DD.MM.RRRR` na `RRRR-MM-DD` za pomocą `re.sub` z grupami. "
                 "Zwróć funkcję `fix_dates(text)` w ```python."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert fix_dates('Start 05.03.2024, koniec 31.12.2026.') == 'Start 2024-03-05, koniec 2026-12-31.'
    assert fix_dates('Dnia 14.02.2031 i 01.01.2000!') == 'Dnia 2031-02-14 i 2000-01-01!'
    assert fix_dates('brak daty') == 'brak daty'
    assert fix_dates('105.03.2024, 31.12.20261, 05x03x2024 i [29.02.2028]') == \\
        '105.03.2024, 31.12.20261, 05x03x2024 i [2028-02-29]'
    assert fix_dates('05-03-2024 / 2024-03-05') == '05-03-2024 / 2024-03-05'
    print('PASS')
_test()
""",
         solution="""import re


def fix_dates(text):
    return re.sub(r'(?<!\\d)(\\d{2})\\.(\\d{2})\\.(\\d{4})(?!\\d)', r'\\3-\\2-\\1', text)
""",
         expect="import re\n\n\ndef fix_dates(text):\n    return re.sub(r'(\\d{2})\\.(\\d{2})\\.(\\d{4})', r'\\3-\\2-\\1', text)\n",)
]


def fill() -> None:
    register(_T)
