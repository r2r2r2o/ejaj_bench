# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prob-zero-jedynka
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
"""prob-zero-jedynka — Edge case: prawdopodobienstwo 0 i 1

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics


def _zero_event(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    if re.match(r'^tak\b', body):
        return 0.0, 'błędny wniosek: zdarzenie o prawdopodobieństwie 0 może być możliwe'
    negates = bool(re.match(r'^nie\b', body) or re.search(
        r'(?:zero|\b0\b)[^.\n]{0,40}\b(?:nie (?:oznacza|implikuje|wyklucza)|to nie niemozliw\w*)', body))
    continuous = bool(re.search(r'\b(?:ciagl\w*|jednostajn\w*|normaln\w*|uniform\w*)\b', body))
    point = bool(re.search(r'\b(?:jedn\w* (?:punkt\w*|wartosc\w*)|pojedyncz\w* punkt\w*|'
                           r'konkretn\w* wartosc\w*|singleton\w*|dokladnie\s+\d|[a-z]\s*=\s*\d)', body))
    zero = bool(re.search(r'\b(?:prawdopodobienstw\w*|miar\w*)[^.\n]{0,26}\b(?:0|zero)\b|\bp\s*\([^)]*\)\s*=\s*0', body))
    impossible = bool(re.search(r'\b(?:zbior\w* pust\w*|pust\w* zbior\w*)\b|∅', body))
    checks = (negates, continuous and point and zero, impossible and negates)
    score = sum(checks) / 3
    return (score if negates else min(score, 0.5)), f'wniosek / punkt rozkładu ciągłego / zbiór pusty: {checks}'

_T: list[Task] = [
    Task(key="prob-zero-jedynka", domain="prawdopodobienstwo", level=2, lang="pl", tags=["edge"],
         title="Edge case: prawdopodobienstwo 0 i 1",
         prompt=("Czy zdarzenie o prawdopodobieństwie 0 jest niemożliwe? Podaj kontrprzykład z rozkładu ciągłego "
                 "i wyjaśnij różnicę między „niemożliwe” a „prawdopodobienstwo 0”."),
         max_tokens=550,
         evaluator=_zero_event,
         expect="Nie — w rozkładzie ciągłym każdej konkretnej wartości (np. dokładnie 1,5 s) odpowiada "
                "prawdopodobienstwo 0, a zdarzenie jest możliwe. P(∅) = 0, ale nie odwrotnie; „niemożliwe” "
                "to zbiór pusty, p = 0 opisuje miarę.")
]


def fill() -> None:
    register(_T)
