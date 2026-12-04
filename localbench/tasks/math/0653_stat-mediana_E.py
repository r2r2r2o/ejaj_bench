# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-mediana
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
"""stat-mediana — Statystyka: mediana parzystej próby

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import SCIENTIFIC_NUMBER, normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_NUMBER = rf'(?:{SCIENTIFIC_NUMBER}|[+-]?\d{{1,40}}(?:[.,]\d{{1,40}}|[ \t]*/[ \t]*[+-]?\d{{1,40}})?)'
_SEP = r'[ \t]*(?:[,;]|\n)\s*'


def _desc(text: str, _ref: str) -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    match = re.fullmatch(rf'srednia\s*[:=]\s*({_NUMBER}){_SEP}'
                         rf'mediana\s*[:=]\s*({_NUMBER}){_SEP}'
                         rf'dominanta\s*[:=]\s*({_NUMBER})\.?', body)
    if not match:
        return 0.0, "wymagane wyłącznie trzy oznaczone wartości"
    values = tuple(scalar(value, scientific=True) for value in match.groups())
    if None in values:
        return 0.0, "niepoprawny zapis wartości"
    correct = sum(value == expected for value, expected in zip(values, (9, 7, 7)))
    # Wszystkie trzy statystyki są wymagane do zaliczenia; zachowaj punkty częściowe.
    return (1.0 if correct == 3 else correct / 4), f"poprawne statystyki: {correct}/3"

_T: list[Task] = [
    Task(key="stat-mediana", domain="statystyka", level=2, lang="pl", title="Statystyka: mediana parzystej próby",
         prompt=("Zbiór: 3, 7, 7, 19. Podaj samą średnią, medianę i dominantę "
                 "w formacie `średnia: X, mediana: Y, dominanta: Z`."),
         max_tokens=300,
         evaluator=_desc,
         expect="średnia: 9, mediana: 7, dominanta: 7")
]


def fill() -> None:
    register(_T)
