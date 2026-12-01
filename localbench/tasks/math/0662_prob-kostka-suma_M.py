# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-kostka-suma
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
"""prob-kostka-suma — Prawdopodobieństwo: suma > 9 dwiema kostkami

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import frac_or_dec
from localbench.answer_fields import agreed, labelled_values, normalize_tex_fractions, scalar
from fractions import Fraction


_legacy_fraction = frac_or_dec([1 / 6], ['1/6', '6/36'], tol=0.01)


def _probability(text: str, reference: str = '') -> tuple[float, str]:
    fields = labelled_values(text, ('p',), separator='=')
    if 'p' in fields:
        parts = [piece for field in fields['p'] for piece in field.split(' (', 1)[0].split('=')]
        return float(agreed(parts, scalar) == Fraction(1, 6)), 'wartość w polu P'
    return _legacy_fraction(normalize_tex_fractions(text), reference)

_T: list[Task] = [
    Task(key="prob-kostka-suma", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: suma > 9 dwiema kostkami",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobienstwo sumy większej od 9? Podaj ułamek. "
                 "Możesz użyć zapisu `P = <ułamek>`."),
         max_tokens=400,
         evaluator=_probability,
         expect="P = 6/36 = 1/6 (sumy 10, 11, 12: 3+2+1 = 6 przypadków).")
]


def fill() -> None:
    register(_T)
