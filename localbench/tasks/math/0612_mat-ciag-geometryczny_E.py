# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-ciag-geometryczny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-ciag-geometryczny — Matematyka: ciąg geometryczny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register


_Q = re.compile(r'(?<!\w)q\s*=\s*', re.I)


def _geometric(text: str, _ref: str = '') -> tuple[float, str]:
    body = normalize_tex_fractions(presentation_text(text))
    fields = list(_Q.finditer(body))
    if len(fields) != 1 or fields[0].start() != 0:
        return 0.0, 'wymagane jedno pole q = <liczba>'
    # Uzasadnienie w nawiasie nie jest częścią wyniku; ułamek i znak są.
    value, opener, explanation = body[fields[0].end():].partition('(')
    if opener and not explanation.removesuffix('.').endswith(')'):
        return 0.0, 'niedomknięte uzasadnienie'
    ok = scalar(value.strip().removesuffix('.')) == 2 and '%' not in value
    return (1.0 if ok else 0.0), 'q = 2' if ok else 'oczekiwano q = 2'


_T: list[Task] = [
    Task(key="mat-ciag-geometryczny", domain="matematyka", level=2, lang="pl", title="Matematyka: ciąg geometryczny",
         prompt=("W ciągu geometrycznym a2 = 6, a5 = 48. Ile wynosi iloraz q? Format: `q = <liczba>`."),
         max_tokens=350,
         evaluator=_geometric,
         expect="q = 2 (6·q³ = 48 → q³ = 8).")
]


def fill() -> None:
    register(_T)
