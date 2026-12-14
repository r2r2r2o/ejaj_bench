# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-regex-kropka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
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
"""basic-regex-kropka — Regex: co robi kropka

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_DOT_ANY = re.compile(
    r'\b(?:dopasow\w*|pasuj\w*|oznacza|reprezentuje|obejmuje|wybiera)\b'
    r'[^;\n]{0,40}\b(?:dowoln\w*|kazd\w*)\s+(?:(?:inny|pojedyncz\w*)\s+)?(?:znak\w*|symbol\w*)'
)
_NEWLINE = r'(?:znak\w*\s+)?(?:now\w+\s+lini\w+|konc\w+\s+wiersz\w+|\\n)'
_EXCLUDES_NEWLINE = re.compile(
    rf'\b(?:poza|oprocz|z\s+wyjatkiem|z\s+wylaczeniem|nie\s+obejmuje|nie\s+dopasowuje)\s+{_NEWLINE}'
)
_INCLUDES_NEWLINE = re.compile(rf'\b(?:wlacznie\s+z|lacznie\s+z|w\s+tym|takze)\s+{_NEWLINE}')
_LITERAL_DOT = re.compile(r'(?<!\\)\\\.|\[\.\]|\\x2e|\\u002e')
_USES_PATTERN = re.compile(
    r'\b(?:uzy\w*|wstaw\w*|zastos\w*|dopasow\w*|dopasuj\w*|zapis\w*|poprzed\w*)\b'
)
_REJECTS_PATTERN = re.compile(
    rf'\bnie\s+(?:{_USES_PATTERN.pattern})'
    rf'|(?:{_LITERAL_DOT.pattern})[^;\n]{{0,30}}(?:nie dopasowuje|dopasowuje\s+{_NEWLINE}|\s+to\s+blad)'
)


def _dot(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = re.split(r'(?<=\w)[.!?](?=\s|$)|[;\n]+', body)
    wildcard = any(_DOT_ANY.search(clause) and _EXCLUDES_NEWLINE.search(clause) for clause in clauses)
    wildcard = wildcard and not any(
        _INCLUDES_NEWLINE.search(clause) and not re.search(r'dotall|\(\?s\)|\bflag\w+\s+s\b', clause)
        or re.search(r'\bnie\s+(?:pasuje|dopasowuje)\s+(?:do\s+)?dowoln\w+\s+znak', clause)
        for clause in clauses
    )
    literal = any(
        _LITERAL_DOT.search(clause) and _USES_PATTERN.search(clause) and not _REJECTS_PATTERN.search(clause)
        for clause in clauses
    )
    return (wildcard + literal) / 2, f'dowolny znak bez nowej linii={wildcard}, literalna kropka={literal}'


_T: list[Task] = [
    Task(key="basic-regex-kropka", domain="regex", level=1, lang="pl", title="Regex: co robi kropka",
         prompt="Co dopasowuje `.` w regexie i jak dopasować literalną kropkę? Jedno zdanie dla każdego.",
          max_tokens=200, evaluator=_dot,
         expect="`.` dopasowuje dowolny znak poza nową linią; literalną kropkę zapisujemy `\\.`.")
]


def fill() -> None:
    register(_T)
