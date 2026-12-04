# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-negacja-zlozona
# verifier_kind=consistency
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""log-negacja-zlozona — Logika: negacja zdania złożonego

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_RAIN = r'(?:opadow\s+)?deszczu'
_DRY = re.compile(rf'nie\s+pada(?:\s+deszcz)?|deszcz\s+nie\s+pada|(?:brak|nie\s+ma)\s+{_RAIN}')
_WARM = re.compile(
    r'nie\s+(?:jest|panuje)\s+zimno|zimno\s+nie\s+jest|(?:brak|nie\s+ma)\s+(?:zimna|chlodu)'
    r'|(?:zimna|chlodu)\s+nie\s+ma'
)
_PREFIX = re.compile(
    r'^(?:co\s+najmniej|przynajmniej)\s+(?:jedno(?:\s+z\s+dwojga)?|'
    r'jeden\s+z\s+warunkow\s+zachodzi)\s*:\s*'
)
_BOTH = r'(?:jedno\s+i\s+drugie|oba(?:\s+warunki)?(?:\s+naraz)?)'
_INCLUSIVE_NOTE = re.compile(
    rf'\s*(?:\(\s*(?:lub\s+{_BOTH}|(?:(?:mozliwe|dopuszczalne)\s+)?{_BOTH}'
    r'(?:\s+sa\s+mozliwe)?)\s*\)|,\s*przy\s+czym\s+oba\s+warunki\s+'
    r'moga\s+zachodzic\s+jednoczesnie)\s*$'
)
_OR = re.compile(r'\s+(?:lub|albo|badz)\s+|\s*∨\s*')


def _unwrap(value: str) -> str:
    """Strip balanced grouping around the entire expression, never around a prefix."""
    if not (value.startswith('(') and value.endswith(')')):
        return value
    stack = []
    closes = {}
    for i, char in enumerate(value):
        if char == '(':
            stack.append(i)
        elif char == ')':
            if not stack:
                return value
            closes[stack.pop()] = i
    if stack:
        return value
    first, last = 0, len(value) - 1
    while closes.get(first) == last:
        first += 1
        last -= 1
        while first <= last and value[first].isspace():
            first += 1
        while first <= last and value[last].isspace():
            last -= 1
    return value[first:last + 1]


def _inclusive_operands(value: str) -> tuple[str, str] | None:
    value = _unwrap(_PREFIX.sub('', value, count=1))
    value = _unwrap(_INCLUSIVE_NOTE.sub('', value, count=1))
    if value.startswith('albo '):
        # A correlative albo...albo needs an explicit both-true alternative.
        match = re.fullmatch(rf'albo\s+(.+?),\s*albo\s+(.+?),\s*albo\s+{_BOTH}', value)
        return (match[1], match[2]) if match else None
    parts = _OR.split(value)
    return (parts[0], parts[1]) if len(parts) == 2 else None

def _demorgan(text: str, _reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    field = re.fullmatch(r'negacja[ \t]*:[ \t]*(.+?)[.!]?', body) if len(body.splitlines()) == 1 else None
    if field and (parts := _inclusive_operands(field[1].strip())):
        left, right = (_unwrap(part.strip()) for part in parts)
        for first, second in ((_DRY, _WARM), (_WARM, _DRY)):
            if first.fullmatch(left) and second.fullmatch(right):
                return 1.0, "poprawna alternatywa dwóch zaprzeczonych warunków"
    return 0.0, "wymagany format Negacja: <alternatywa nierozłączna dwóch negacji>"

_T: list[Task] = [
    Task(key="log-negacja-zlozona", domain="logika", level=2, lang="pl",
         title="Logika: negacja zdania złożonego",
         prompt=("Zapisz negację zdania „Pada deszcz i jest zimno”, używając praw de Morgana, "
                 "bez negowania zdania jako całości. Podaj tylko jedną linię: `Negacja: <zdanie>`."),
         max_tokens=250,
         evaluator=_demorgan,
         expect="Negacja: nie pada deszcz lub nie jest zimno.")
]


def fill() -> None:
    register(_T)
