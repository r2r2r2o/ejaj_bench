# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-countable
# verifier_kind=rubric_judge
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
"""en-h-countable — English: countable vs uncountable quantifiers (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_REFERENCE = ('Information i advice to rzeczowniki niepoliczalne i w tym użyciu nie mają liczby mnogiej. '
              'She gave me much information and little advice.')
_ORIGINAL = r'she\s+gave\s+me\s+many\s+informations\s+and\s+few\s+advices'
_ORIGINAL_QUOTE = rf'(?:"{_ORIGINAL}[.]?"|„{_ORIGINAL}[.]?”|“{_ORIGINAL}[.]?”)'
_CORRECTION = re.compile(
    r'she\s+gave\s+me\s+(?:(?:much|a lot of|lots of|plenty of|a great deal of)\s+information|'
    r'(?:many|numerous|a lot of)\s+(?:pieces|bits|items)\s+of\s+information)\s+and\s+'
    r'(?:(?:very\s+)?little\s+advice|(?:very\s+)?few\s+(?:pieces|bits|items)\s+of\s+advice)',
)


def _countability(text: str, _ref: str = '') -> tuple[float, str]:
    body = ' '.join(fold_diacritics(presentation_text(text).casefold()).split())
    # Only the quoted input, explicitly introduced as such, is not a proposed correction.
    body = re.sub(rf'\b(?:w\s+zdaniu|oryginal(?:ne\s+zdanie)?|wyjsciowe\s+zdanie|'
                  rf'bledn(?:ie|e\s+zdanie|a\s+wersja))\s*:?\s*'
                  rf'(?:{_ORIGINAL_QUOTE}|{_ORIGINAL}(?=[.!?;]|$))', '', body)
    body = re.sub(rf'(?:{_ORIGINAL_QUOTE}|\b{_ORIGINAL})(?=\s*(?:→|->|=>))', '', body)
    variants = re.findall(r'\bshe\s+gave\s+me[^.!?;\n"”]*', body)
    corrected = bool(variants) and all(_CORRECTION.fullmatch(v.strip(' ,„“')) for v in variants)
    rule = re.search(r'\b(?:niepoliczaln\w*|uncountable|mass nouns?|nie\s+sa\s+policzaln\w*)\b', body)
    contrary = re.search(r'(?<!nie )\b(?:to|sa|jako)\s+(?:rzeczowniki\s+)?(?:policzaln\w*|countable)\b', body)
    score = 0.0 if contrary else (int(bool(rule)) + int(corrected)) / 2
    return score, f'reguła={bool(rule)}, pełne zdanie z zachowaniem ilości={corrected}'

_T: list[Task] = [
    Task(key="en-h-countable", domain="angielski", level=4, tags=["edge", "statyczna"],
             title="English: countable vs uncountable quantifiers (hard)",
             prompt=(
                 "Popraw zdanie: „She gave me many informations and few advices”. Wyjaśnij regułę "
                 "i podaj poprawną wersję."
             ),
             max_tokens=500,
             evaluator=_countability, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
