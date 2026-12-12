# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-h-ryczalt-czy-godziny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-h-ryczalt-czy-godziny — Rozumowanie: ryczałt a koszt godzin (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_NUMBER = r'[+-]?\d{1,20}(?:[.,]\d{1,20})?'
_HOURS = re.compile(rf'(?<![\w.,+-])({_NUMBER}|piec|pieciu)\s*(?:godz\w*|h)\b')
_VALUE = re.compile(rf'\bh\s*=\s*({_NUMBER})\b')
_EQUAL = re.compile(r'\b(?:rownosc|rown[ey]|rownaja|zrown\w*|remis|tyle samo|punkt przeciecia)\b')
_NOT_EQUAL = re.compile(r'\bnie\s+(?:(?:jest|sa|bedzie|beda)\s+)?(?:rown\w*|zrown\w*)\b')
_SHORT = re.compile(
    r'\b(?:krotk\w* (?:prac\w*|zlecen\w*|czas\w*)|(?:ponizej|mniej niz|przed)\s+'
    r'(?:5|piec|pieciu)(?:\s*(?:godz\w*|h))?)\b(?![.,]\d)|\bh\s*<\s*5\b(?![.,]\d)'
    r'|(?<!\d)5\s*>\s*h\b'
)
_FIRST = re.compile(r'\b(?:pierwsz\w*|firma\s*(?:1|i)|bez oplaty stalej|200\s*(?:zl\s*)?/\s*h)\b')
_SECOND = re.compile(r'\b(?:drug\w*|firma\s*(?:2|ii))\b')
_CHEAPER = re.compile(r'\b(?:tansz\w*|oplaca sie|mniej koszt\w*|koszt\w* mniej|wygrywa|korzystniejsz\w*)\b')
_NEGATION = re.compile(r'\b(?:nie|wcale nie)\s+(?:jest\s+)?(?:tansz\w*|oplaca sie|wygrywa)\b')
_REFERENCE = (
    'Koszty są równe przy 5 godzinach: 200·5 = 120·5 + 400 = 1000 zł. '
    'Przy krótkiej pracy tańsza jest pierwsza firma, bo nie pobiera opłaty stałej.'
)


def _compare_offers(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold().replace(r'\cdot', '·')
    times = set()
    winners = set()
    for clause in re.split(r'[;\n!?]|\.(?!\d)|,\s*(?=(?:a|natomiast)\b)', body):
        equal_claim = _EQUAL.search(clause) and not _NOT_EQUAL.search(clause)
        if equal_claim:
            times.update(5 if value in {'piec', 'pieciu'} else scalar(value) for value in _HOURS.findall(clause))
        if equal_claim or re.search(r'\b200\s*[·*]?\s*h\s*=\s*120', clause):
            times.update(scalar(value) for value in _VALUE.findall(clause))
        if _SHORT.search(clause) and _CHEAPER.search(clause):
            if _FIRST.search(clause) and not _NEGATION.search(clause):
                winners.add(1)
            if _SECOND.search(clause) or _NEGATION.search(clause):
                winners.add(2)
    equal_at_five = times == {5}
    first_is_cheaper = winners == {1}
    return (equal_at_five + first_is_cheaper) / 2, (
        f'równość po 5 h: {equal_at_five}; pierwsza tańsza przy krótkiej pracy: {first_is_cheaper}'
    )

_T: list[Task] = [
    Task(key='rozum-h-ryczalt-czy-godziny', domain='rozumowanie', level=4, tags=["edge"],
             title='Rozumowanie: ryczałt a koszt godzin (H)',
             prompt='Dwie firmy remontowe. Pierwsza bierze 200 zł za roboczogodzinę i 0 zł opłaty stałej. Druga bierze 120 zł za roboczogodzinę plus 400 zł opłaty stałej. Przy jakiej liczbie godzin koszt jest równy i która firma jest tańsza przy krótkiej pracy?',
             max_tokens=900,
              evaluator=_compare_offers, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
