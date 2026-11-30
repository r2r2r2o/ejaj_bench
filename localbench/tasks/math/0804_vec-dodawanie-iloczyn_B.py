# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-dodawanie-iloczyn
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""vec-dodawanie-iloczyn — Wektory: suma i iloczyn skalarny

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _has_numbers(text: str, values: list[float]) -> bool:
    from localbench.util import numbers

    found = numbers(text or "")
    return all(any(abs(f - v) <= 2e-3 * max(1.0, abs(v)) for f in found) for v in values)

def _sum_dot(text: str) -> tuple[float, str]:
    """suma [5,1,5] oraz a·b = 8 (suma musi mieć poprawną strukturę wektorową)."""
    import re

    from localbench.tasks._internal.ext import seq as _seq

    low = (text or "").lower()
    if not re.search(r"suma|\+|dodaw", low) or not re.search(r"skalarn|·|dot|iloczyn", low):
        return 0.0, "brak opisu: potrzebna suma wektorów ORAZ iloczyn skalarny"
    s_sum, d_sum = _seq([[5, 1, 5]])(text)
    ok_dot = _has_numbers(text.split("·b")[-1] if "·b" in text else text, [8])
    if not ok_dot:
        # akceptuj jawne "iloczyn skalarny: 8"
        low = (text or "").lower()
        pos = low.find("skalarn")
        ok_dot = pos >= 0 and _has_numbers(text[pos:pos + 40], [8])
    score = 0.5 * s_sum + 0.5 * ok_dot
    return round(score, 2), f"suma={s_sum:.2f} | a·b={'ok' if ok_dot else 'NIE'}"

_T: list[Task] = [
    Task(key="vec-dodawanie-iloczyn", domain="wektory", level=1, lang="pl",
         title="Wektory: suma i iloczyn skalarny",
         prompt=("Dane są wektory a = [1, 2, 3] i b = [4, −1, 2]. Podaj a + b oraz a·b. "
                 "Format: `suma: [x, y, z], a·b: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _sum_dot(t),
         expect="suma: [5, 1, 5], a·b: 8 (4 − 2 + 6).")
]


def fill() -> None:
    register(_T)
