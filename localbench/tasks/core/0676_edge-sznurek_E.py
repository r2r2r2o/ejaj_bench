# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-sznurek
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""edge-sznurek — Pułapka: cięcie sznurka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_FIELDS = (('Kawałki', re.compile(r'\bkawalk\w*\s*[:=]\s*(\d+)'), 10),
           ('Cięcia', re.compile(r'\bciec\w*\s*[:=]\s*(\d+)'), 9))
_ALTERNATIVE = re.compile(r'^\s*\)?\s*(?:lub|albo|czy|ewentualnie|or|/)\s*\d')


def _rope(text: str, _ref: str = '') -> tuple[float, str]:
    """Po 0,5 za `Kawałki: 10` i `Cięcia: 9`; rozstrzyga ostatnia deklaracja pola, alternatywa ją zeruje."""
    body = fold_diacritics(presentation_text(text)).casefold()
    score, notes = 0.0, []
    for name, pattern, expected in _FIELDS:
        found = list(pattern.finditer(body))
        if not found:
            notes.append(f'{name}: brak')
            continue
        last = found[-1]
        if _ALTERNATIVE.search(body[last.end():last.end() + 12]):
            notes.append(f'{name}: alternatywa')
        elif int(last.group(1)) == expected:
            score += 0.5
            notes.append(f'{name}: ok')
        else:
            notes.append(f'{name}: {last.group(1)} zamiast {expected}')
    return score, ' | '.join(notes)


_T: list[Task] = [
    Task(key="edge-sznurek", domain="logika", level=2, lang="pl", tags=["edge"],
         title="Pułapka: cięcie sznurka",
         prompt=("Masz 100-metrowy sznurek. Tniesz go co 10 metrów. Ile kawałków dostaniesz i ile cięć wykonasz? "
                 "Format: `Kawałki: A, Cięcia: B`."),
         max_tokens=250,
         evaluator=_rope,
         expect="Kawałki: 10, Cięcia: 9 (n kawałków wymaga n−1 cięć).")
]


def fill() -> None:
    register(_T)
