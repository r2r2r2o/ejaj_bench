# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-wyznacznik-3x3
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=1a6562590ef19d10
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-wyznacznik-3x3 — Macierze: wyznacznik 3×3

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from functools import wraps
import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_numeric = has_num(-3, 1e-9)
_RESULT_FIELD = re.compile(r'\b(?:(det)[ \t]*=|(?:wynik|odpowied[źz])[ \t]*[:=])[ \t]*', re.I)


@wraps(_numeric)
def _determinant(text: str, _ref: str = '') -> tuple[float, str]:
    # Rozpoznaj osobno każdą deklarację, przed uzasadnieniem po kropce.
    body = presentation_text(text)
    fields = list(_RESULT_FIELD.finditer(body))
    if not any(field[1] for field in fields):
        return 0.0, 'brak deklaracji det = <liczba>'
    for i, field in enumerate(fields):
        end = fields[i + 1].start() if i + 1 < len(fields) else len(body)
        value = re.split(r'[\n;()]|\.(?!\d)', body[field.end():end], maxsplit=1)[0]
        if '%' in value or scalar(value, scientific=True) != -3:
            return 0.0, 'niepoprawny lub sprzeczny wyznacznik'
    return 1.0, 'det = −3'

_T: list[Task] = [
    Task(key="mat-wyznacznik-3x3", domain="macierze", level=3, lang="pl",
         title="Macierze: wyznacznik 3×3",
         prompt="Oblicz wyznacznik macierzy [[1, 2, 3], [4, 5, 6], [7, 8, 10]]. Format: `det = <liczba>`.",
         max_tokens=500,
         evaluator=_determinant,
         expect="det = −3. Rozwinięcie Laplace'a: 1·(50−48) − 2·(40−42) + 3·(32−35) = 2 + 4 − 9.")
]


def fill() -> None:
    register(_T)
