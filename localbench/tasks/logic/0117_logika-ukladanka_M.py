# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-ukladanka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""logika-ukladanka — Zagadka z przypisaniem

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.single_answer import CORRECTION
from localbench.util import fold_diacritics

_CITY = re.compile(r'\b(warszaw|krakow|gdansk)\w*')
# `Celina: <miasto>` albo zdanie „Celina mieszka w <mieście>”.
_VALUE = r'(?:(?!\bcelin)[^\n])*'  # do końca linii albo do następnej wzmianki o Celinie
_LABEL = re.compile(r'\bcelin\w*\s*[:=–—-]\s*(?P<value>' + _VALUE + ')')
_SENTENCE = re.compile(r'\bcelin\w*\s+(?P<neg>nie\s+)?(?:mieszka\s+|zamieszkuje\s+|jest\s+)?(?:w|we)\s+'
                       r'(?P<value>(?:warszaw|krakow|gdansk)' + _VALUE + ')')
_ALTERNATIVE = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b|\bnie\s+(?:wiadomo|da\s+sie|mozna)\b')


def _sentence_around(body: str, start: int) -> str:
    left = max(body.rfind(mark, 0, start) for mark in '.!?\n')
    right = min((i for i in (body.find(mark, start) for mark in '.!?\n') if i >= 0), default=len(body))
    return body[left + 1:right]


def _celina(text: str, _ref: str = '') -> tuple[float, str]:
    """Ostatnie stwierdzenie o Celinie (etykieta albo zdanie) ma wskazać jedno miasto: Warszawę."""
    body = fold_diacritics(presentation_text(text)).casefold()
    claims = list(_LABEL.finditer(body)) + list(_SENTENCE.finditer(body))
    if claims:
        claim = max(claims, key=lambda m: m.start())
        if _ALTERNATIVE.search(_sentence_around(body, claim.start())):
            return 0.0, 'alternatywa albo brak rozstrzygnięcia'
        if claim.groupdict().get('neg'):
            return 0.0, 'zanegowane miasto'
        value, rest = claim.group('value'), body[claim.start('value'):]
        corrections = [c for c in CORRECTION.finditer(rest) if _CITY.search(rest[c.end():])]
        if corrections:
            value = rest[corrections[-1].end():]
    elif '\n' not in body.strip():
        value = body
    else:
        return 0.0, 'brak `Celina: <miasto>`'
    value = re.split(r'\.(?!\d)|[;,(]|\s[–—-]\s', value, maxsplit=1)[0]
    if re.match(r'\s*nie\b', value):
        return 0.0, 'zanegowane miasto'
    cities = {m.group(1) for m in _CITY.finditer(value)}
    if cities != {'warszaw'}:
        return 0.0, f'miasto Celiny: {sorted(cities) or "brak"}'
    return 1.0, 'Celina: Warszawa'



_T: list[Task] = [
    Task(
        key="logika-ukladanka", domain="logika", level=3,
        title="Zagadka z przypisaniem",
        prompt=(
            "Trzy osoby (Ania, Bartek, Celina) mieszkają w trzech miastach: Warszawa, Kraków, Gdańsk — każda w innym.\n"
            "Ania nie mieszka w Warszawie. Bartek mieszka w Gdańsku. Gdzie mieszka Celina?\n"
            "Format: `Celina: <miasto>`."
        ),
        max_tokens=300,
        evaluator=_celina,
        expect="Celina: Warszawa",
    )
]


def fill() -> None:
    register(_T)
