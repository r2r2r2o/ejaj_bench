# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-kazde-zdanie-inne
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""instr-u-kazde-zdanie-inne — Instrukcje: każde zdanie z innym początkiem (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re
import unicodedata

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_PROMPT = 'Napisz cztery zdania o elastycznej organizacji obowiązków. Każde zdanie musi zaczynać się inną literą, żadne nie może zawierać litery „w”, a ostatnie musi kończyć się słowem „efekty”.'
_FLEXIBLE = re.compile(r'\b(?:elastycz\w*|autonomi\w*|zmien\w*|zmian\w*|dostos\w*|dopas\w*|regul\w*)\b')
_DUTIES = re.compile(r'\b(?:plan\w*|grafik\w*|zadan\w*|obowiazk\w*|priorytet\w*|harmonogram\w*)\b')
_SENTENCE = re.compile(r'[^.!?]+[.!?]+[”’"»)]*')
_ENDING = re.compile(r'(?i)\befekty[”’"»)]*[.!?]+[”’"»)]*$')


def _cztery_zdania(text: str, _reference: str = '') -> tuple[float, str]:
    body = unicodedata.normalize('NFC', presentation_text(text))
    if not body or body == _PROMPT:
        return 0.0, 'brak samodzielnej odpowiedzi'
    sentences = _SENTENCE.findall(body)
    complete = ''.join(sentences).strip() == body
    cleaned = [sentence.strip().lstrip('„«“"(') for sentence in sentences]
    initials = [s[0].casefold() for s in cleaned if s and s[0].isalpha()]
    four = complete and len(cleaned) == 4 and len(initials) == 4
    distinct = len(initials) >= 2 and len(set(initials)) == len(cleaned)
    # Warunek liczy się tylko w prawdziwej odpowiedzi (test_0762: „?x?” nie może punktować).
    no_w = complete and len(initials) >= 2 and 'w' not in body.casefold()
    ending = bool(complete and cleaned and _ENDING.search(cleaned[-1]))
    plain_sentences = [fold_diacritics(sentence).casefold() for sentence in cleaned]
    topic = any(_FLEXIBLE.search(sentence) and _DUTIES.search(sentence) for sentence in plain_sentences)
    return (four + distinct + no_w + ending + topic) / 5, (
        f'temat: {topic}; cztery zdania: {four}; różne początki: {distinct}; bez w: {no_w}; '
        f'ostatnie słowo „efekty”: {ending}'
    )

_T: list[Task] = [
    Task(key='instr-u-kazde-zdanie-inne', domain='instrukcje',
             level=6,
             tags=[],
             title='Instrukcje: każde zdanie z innym początkiem (U)',
             prompt=_PROMPT,
             max_tokens=1100,
             evaluator=_cztery_zdania,
             solution='Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.', expect="""Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.""")
]


def fill() -> None:
    register(_T)
