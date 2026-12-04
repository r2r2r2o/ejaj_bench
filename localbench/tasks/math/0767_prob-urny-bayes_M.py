# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-urny-bayes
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prob-urny-bayes — Prawdopodobieństwo: urny i prawdopodobieństwo odwrotne

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction

from localbench.answer_fields import single_labelled_scalar
from localbench.tasks import Task, register

_REFERENCE = "P(A|czerwona) = 1/3 (P(A∩R)=0,5·0,4=0,2; P(B∩R)=0,5·0,8=0,4; 0,2/0,6)."


def _posterior(text: str, _ref: str = '') -> tuple[float, str]:
    label = r'P[ \t]*\([ \t]*A[ \t]*\|[ \t]*czerwona[ \t]*\)[ \t]*='
    return float(single_labelled_scalar(text, label) == Fraction(1, 3)), 'oczekiwano P(A|czerwona) = 1/3'

_T: list[Task] = [
    Task(key="prob-urny-bayes", domain="prawdopodobienstwo", level=3, lang="pl",
         title="Prawdopodobieństwo: urny i prawdopodobieństwo odwrotne",
         prompt=("Dwie urny: A (2 czerwone, 3 białe), B (4 czerwone, 1 biała). Losujesz urnę z p = 1/2, "
                 "potem jedną kulę — wypadła czerwona. Jakie jest prawdopodobieństwo, że losowałeś z urny A? "
                 "Format: `P(A|czerwona) = <liczba>`."),
         max_tokens=900,
         evaluator=_posterior, expect=_REFERENCE, solution=_REFERENCE)
]


def fill() -> None:
    register(_T)
