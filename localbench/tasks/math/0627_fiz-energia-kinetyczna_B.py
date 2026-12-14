# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-energia-kinetyczna
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=ad57366865126e55
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-energia-kinetyczna — Fizyka: energia kinetyczna

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import CORRECTION, keep_attributes
from localbench.util import fold_diacritics

_RESULT = re.compile(
    r'(?:(?:e_?k|energia kinetyczna|wynik|odpowiedz)\s*(?:[:=]|to\b|wynosi\b)\s*)?'
    r'(?:[\d\s.,()+*/·×^\-½²mv]+=)*'
    r'\s*([+-]?\d+(?:[.,]\d+)?)\s*(?:j|dzul(?:e|i|ow)?)'
    r'(?:\s+\((.*)\))?[.!]?'
)
_REJECTED_NOTE = re.compile(r'\s*(?:to\s+)?(?:blad|bledn\w*|niepoprawn\w*|lub|albo)\b')


def _kinetic_energy(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = re.sub(r'\\(?:mathrm|text)\s*\{\s*j\s*\}', 'j', body)
    body = re.sub(r'\\(?:cdot|times)\b', '·', body).replace(r'\,', ' ')
    body = re.sub(r'\^\{(\d+)\}', r'^\1', body)
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():].strip()

    lines = [line.strip() for line in body.splitlines() if line.strip()]
    results = [_RESULT.fullmatch(line) for line in lines]
    correct = bool(results and results[-1]) and all(
        scalar(match[1]) == 100 and not _REJECTED_NOTE.match(match[2] or '')
        for match in results if match
    )
    return float(correct), 'oczekiwano jednoznacznego wyniku 100 J'


_T: list[Task] = [
    Task(key="fiz-energia-kinetyczna", domain="fizyka", level=1, lang="pl", title="Fizyka: energia kinetyczna",
         prompt=("Ciało o masie 2 kg porusza się z prędkością 10 m/s. Ile wynosi energia kinetyczna? "
                 "Format: `Ek = <liczba> J`."),
         max_tokens=300,
         evaluator=keep_attributes(_kinetic_energy, has_num(100, 0.01, ["j", "dzul", "ek"])),
         expect="Ek = 100 J (½·2·10²).")
]


def fill() -> None:
    register(_T)
