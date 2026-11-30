# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-iloczyn-mieszany
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""vec-iloczyn-mieszany — Wektory: iloczyn mieszany i objętość

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _mixed(text: str) -> tuple[float, str]:
    body = (text or '').replace('−', '-')
    matches = list(re.finditer(r'(?i)\bwynik\s*[:=]\s*([+-]?\d+(?:[.,]\d+)?)', body))
    if matches:
        values = [float(m.group(1).replace(',', '.')) for m in matches]
        return (1.0 if values == [-3.0] else 0.0), f'oznaczony wynik: {values}'
    if re.fullmatch(r'\s*-3(?:[.,]0+)?\s*[.!]?\s*', body):
        return 1.0, 'poprawnie −3'
    return 0.0, 'oczekiwano oznaczonego wyniku −3'

_T: list[Task] = [
    Task(key="vec-iloczyn-mieszany", domain="wektory", level=3, lang="pl",
         title="Wektory: iloczyn mieszany i objętość",
         prompt=("Oblicz iloczyn mieszany (a × b)·c dla a = [1, 2, 3], b = [4, 5, 6], c = [7, 8, 10]. "
                 "Format: `Wynik: <liczba>`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _mixed(t),
         expect="Wynik: −3 (wartość bezwzględna to objętość równoległościanu).")
]


def fill() -> None:
    register(_T)
