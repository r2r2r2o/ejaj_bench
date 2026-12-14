# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-sub-cenzura
# verifier_kind=exec
# execution_requirement=always
# capability_group=web_api_formaty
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
"""rx-sub-cenzura — Regex: cenzura słów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="rx-sub-cenzura", domain="regex", level=2, lang="pl", title="Regex: cenzura słów",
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
    assert censor('GŁUPI, głupi oraz iDiOtA!') == '*****, ***** oraz ******!'
    assert censor('antyidiota i głupiutki, ale „głupi”.') == 'antyidiota i głupiutki, ale „*****”.'
    assert censor('') == ''
    print('PASS')
_test()
""",
         solution="""import re

WZORCE = re.compile(r'\\b(?:idiota|głupi)\\b', re.IGNORECASE)


def censor(text):
    return WZORCE.sub(lambda m: '*' * len(m.group()), text)
""",
         expect="""import re

WZORCE = re.compile(r'idiota|głupi', re.IGNORECASE)


def censor(text):
    return WZORCE.sub(lambda m: '*' * len(m.group()), text)
""",)
]


def fill() -> None:
    register(_T)
