# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-wyznacznik-2x2
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=8527a891e2241369
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-wyznacznik-2x2 — Macierze: wyznacznik 2×2

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.answer_fields import single_labelled_scalar
from localbench.tasks import Task, register


_VALUE = -14


def _determinant(text: str, _ref: str = '') -> tuple[float, str]:
    result = single_labelled_scalar(text.replace('{,}', ','), r'(?:\\?det)[ \t]*=')
    return float('%' not in text and result == _VALUE), 'oczekiwano jednego wyniku: det = -14'


_determinant.kind = 'numeric'  # type: ignore[attr-defined]
_determinant.expected = _VALUE  # type: ignore[attr-defined]
_determinant.tolerance = 0  # type: ignore[attr-defined]

_T: list[Task] = [
    Task(key="mat-wyznacznik-2x2", domain="macierze", level=1, lang="pl",
         title="Macierze: wyznacznik 2×2",
         prompt="Podaj wyznacznik macierzy [[3, 8], [4, 6]]. Format: `det = <liczba>`.",
         max_tokens=250,
          evaluator=_determinant,
          expect="det = -14")
]


def fill() -> None:
    register(_T)
