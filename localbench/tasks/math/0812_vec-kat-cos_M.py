# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-kat-cos
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""vec-kat-cos — Wektory: cosinus kąta

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _cos(text: str) -> tuple[float, str]:
    from fractions import Fraction
    body = (text or '').replace('−', '-')
    m = re.search(r'(?i)\bcos(?:inus)?\s*=\s*([+-]?\d+)\s*/\s*(\d+)', body)
    if not m or int(m.group(2)) == 0:
        return 0.0, 'brak ułamka przypisanego do cos'
    value = Fraction(int(m.group(1)), int(m.group(2)))
    if value != Fraction(4, 9):
        return 0.0, f'błędna wartość cos: {value}'
    suffix = body[m.end():]
    approx = re.search(r'(?:≈|~|≃|\b(?:okolo|około|w przybliżeniu|w przyblizeniu)\s*)\s*([+-]?\d+[.,]\d+)', suffix, re.I)
    if approx and abs(float(approx.group(1).replace(',', '.')) - 4/9) <= .0001:
        return 1.0, 'poprawny ułamek i przybliżenie'
    return 0.5, 'poprawny ułamek, brak poprawnego przybliżenia'

_T: list[Task] = [
    Task(key="vec-kat-cos", domain="wektory", level=3, lang="pl",
         title="Wektory: cosinus kąta",
         prompt=("Oblicz cosinus kąta między u = [2, −1, 2] i w = [1, 2, 2]. Podaj dokładną wartość "
                 "(ułamek) i przybliżenie. Format: `cos = <ułamek>`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _cos(t),
         expect="cos = 4/9 ≈ 0,4444 (u·w = 4, |u| = |w| = 3).")
]


def fill() -> None:
    register(_T)
