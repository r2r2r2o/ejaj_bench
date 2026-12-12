# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-lancuch-przeksztalcen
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
"""instr-u-lancuch-przeksztalcen — Instrukcje: łańcuch przekształceń tekstu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics


_REFERENCE = ('Po usunięciu A i O zostaje PRGRMWNIE. Odwrócenie daje EINWMRGRP. '
               'Pierwsza litera to E, ostatnia litera to P.')
_TRAILER = r'(?=\s*(?:[.,;!?]|\n|$|\bi\s+(?:ostatnia|pierwsza)\b))'
_STAGE_RESULT = r'\s*(?::|=|→|zostaje\b|daje\b|otrzymujemy\b)\s*[„"«]?([a-z]+)[”"»]?' + _TRAILER
_REMOVAL = re.compile(r'\b(?:po usunieciu|usuniecie)\b[^.:;\n]{0,40}?' + _STAGE_RESULT)
_REVERSAL = re.compile(r'\b(?:po odwroceniu|odwrocenie)\b[^.:;\n]{0,35}?' + _STAGE_RESULT)
_COMPACT = re.compile(r'\b([a-z]{5,})\s*(?:→|->)\s*([a-z]{5,})' + _TRAILER)
_FIRST = re.compile(
    r'\b(?:pierwsza(?: litera)?\s*(?:to|[:=])|(?:zaczyna sie|na poczatku)\s*(?:na)?)\s*[„"«]?([a-z])[”"»]?'
    + _TRAILER
)
_LAST = re.compile(
    r'\b(?:ostatnia(?: litera)?\s*(?:to|[:=])|(?:konczy sie|na koncu)\s*(?:na)?)\s*[„"«]?([a-z])[”"»]?'
    + _TRAILER
)


def _chain(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    removed = set(_REMOVAL.findall(body))
    reversed_ = set(_REVERSAL.findall(body))
    for before, after in _COMPACT.findall(body):
        removed.add(before)
        reversed_.add(after)
    reduction = removed == {'prgrmwnie'}
    reversal = reversed_ == {'einwmrgrp'}
    first = set(_FIRST.findall(body)) == {'e'}
    last = set(_LAST.findall(body)) == {'p'}
    return (reduction + reversal + first + last) / 4, (
        f'usunięcie: {reduction}; odwrócenie: {reversal}; pierwsza: {first}; ostatnia: {last}'
    )

_T: list[Task] = [
    Task(key="instr-u-lancuch-przeksztalcen", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń tekstu (ultra hard)",
             prompt=(
                 "Weź słowo PROGRAMOWANIE. Usuń wszystkie litery A i O. Odwróć wynik. Podaj "
                 "pierwszą i ostatnią literę. Pokaż ciąg po usunięciu liter oraz ciąg po odwróceniu."
             ),
             max_tokens=700,
             evaluator=_chain,
             solution=_REFERENCE,
             expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
