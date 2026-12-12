# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-wartosc-oczekiwana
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
"""prob-wartosc-oczekiwana — Prawdopodobieństwo: wartość oczekiwana i wariancja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from fractions import Fraction
import re

from localbench.answer_fields import labelled_values, normalize_tex_fractions, scalar
from localbench.tasks import Task, register


_MEAN = ('e', 'e(x)', 'wartosc oczekiwana')
_VARIANCE = ('var', 'var(x)', 'wariancja')


def _matches_moment(raw: str, expected: Fraction) -> bool:
    value = scalar(raw)
    if value is None or '%' in raw:
        return False
    if value == expected:
        return True
    decimal = re.fullmatch(r'[+-]?\d{1,40}[.,](\d{1,40})', raw)
    return bool(decimal and abs(value - expected) < Fraction(1, 2 * 10 ** len(decimal[1])))


def _die_moments(text: str, _ref: str = '') -> tuple[float, str]:
    body = normalize_tex_fractions(text).replace(r'\approx', '≈')
    body = re.sub(r'(?i)\b(e|var)\s*\(\s*x\s*\)', r'\1(x)', body)
    fields = labelled_values(body, _MEAN + _VARIANCE, separator=r'\s*(?:[:=]|wynosi)', inline_comma=True)
    checks = []
    for labels, target in ((_MEAN, Fraction(7, 2)), (_VARIANCE, Fraction(35, 12))):
        values = [value for label in labels for value in fields.get(label, [])]
        tokens = [token.strip() for value in values for token in re.split(r'[≈=()]', value) if token.strip()]
        checks.append(bool(tokens) and all(_matches_moment(token, target) for token in tokens)
                      and all(value.strip() for value in values))
    return sum(checks) / 2, f'wartość oczekiwana: {checks[0]}; wariancja: {checks[1]}'

_T: list[Task] = [
    Task(key="prob-wartosc-oczekiwana", domain="prawdopodobienstwo", level=2, lang="pl",
         title="Prawdopodobieństwo: wartość oczekiwana i wariancja",
         prompt=("Rzucamy sześcienną kostką. Podaj wartość oczekiwaną E(X) i wariancję Var(X). "
                 "Format: `E = X, Var = Y`."),
         max_tokens=400,
          evaluator=_die_moments,
         expect="E = 3,5 (21/6), Var = 35/12 ≈ 2,9167.")
]


def fill() -> None:
    register(_T)
