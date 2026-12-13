# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-koty-ogon
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-koty-ogon — Logika: prosta dedukcja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_DECISION = re.compile(r'^(?:odpowiedz\s*:\s*)?(tak|nie)\b(?!\s*(?:albo|lub|czy|/))')
_CAT = re.compile(r'\bfilemon\w*[^.!?]{0,40}\b(?:jest kotem|to kot|nalezy do kotow)\b')
_RULE = re.compile(r'\b(?:wszystkie koty maja ogon\w*|kazdy kot ma ogon\w*|koty maja ogon\w*)\b')


def _cat_deduction(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    decision = _DECISION.match(body)
    if decision:
        body = body[decision.end():].lstrip(' \t\n.,:;—–-')
    sentences = [sentence.strip() for sentence in re.split(r'[.!?]+', body) if sentence.strip()]
    reason = (
        len(sentences) == 1
        and bool(_CAT.search(sentences[0]) and _RULE.search(sentences[0]))
        and not re.search(r'\b(?:filemon\w* nie (?:jest kotem|ma ogona)|nie wszystkie koty)\b', body)
    )
    yes = bool(decision and decision[1] == 'tak' and not re.search(r'(?:^|[.!?])\s*nie[.!?]?(?:\s*$)', body))
    return (yes + reason) / 2, f'odpowiedź Tak: {yes}; poprawne uzasadnienie w jednym zdaniu: {reason}'

_T: list[Task] = [
    Task(key="basic-koty-ogon", domain="logika", level=1, lang="pl", title="Logika: prosta dedukcja",
         prompt=("Wszystkie koty mają ogony. Filemon jest kotem. Czy Filemon ma ogon? Odpowiedz `Tak` lub `Nie` "
                 "i podaj jedno zdanie uzasadnienia."),
          max_tokens=200, evaluator=_cat_deduction,
         expect="Tak — Filemon jest kotem, a wszystkie koty mają ogony.")
]


def fill() -> None:
    register(_T)
