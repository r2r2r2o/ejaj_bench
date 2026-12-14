# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-u-kwantyfikatory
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""logika-u-kwantyfikatory — Logika: kolejność kwantyfikatorów (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_FIRST = r'\bpierwsze\b(?:\s+zdanie)?'
_SECOND = r'\bdrugie\b(?:\s+zdanie)?'
_LABEL = r'\s*(?:[:=]|\bto\b)?\s*'
_VARIABLE = r'\s*(?:[a-z](?:_[a-z0-9]+)?\s*)?'
_FOR_EACH_SOME = rf'∀{_VARIABLE}∃'
_SOME_FOR_EACH = rf'∃{_VARIABLE}∀'

_DEPENDENT = re.compile(
    r'nauczyciel\s+moze\s+zalezec\s+od\s+ucznia|'
    r'rozni\s+uczniowie\s+moga\s+miec\s+roznych\s+nauczycieli|'
    r'kazdemu\s+uczniowi\s+mozna\s+przypisac\s+innego\s+nauczyciela|'
    r'(?:moze|moga)\b[^.!?;\n]{0,40}\binny\w*\s+nauczyciel\w*\s+dla\s+kazdego\s+ucznia'
)
_COMMON = re.compile(
    r'wymaga\s+(?:jednego\s+)?wspolnego\s+nauczyciela\s+dla\s+wszystkich|'
    r'musi\s+byc\s+wspolny\s+dla\s+wszystkich|'
    r'jeden\s+nauczyciel\s*,?\s*ten\s+sam\s+dla\s+wszystkich|'
    r'(?:jeden\s+konkretny|ten\s+sam)\s+nauczyciel\s*,?\s*ktory\s+uczy\s+(?:wszystkich|kazdego)|'
    rf'(?:\bw\s+drugim\b(?:\s+zdaniu)?|{_SECOND}{_LABEL})\s*'
    r'(?:jeden|ten\s+sam)\s+nauczyciel\s+uczy\s+(?:wszystkich|kazdego)'
)
_REVERSED = re.compile(
    rf'{_FIRST}{_LABEL}{_SOME_FOR_EACH}|{_SECOND}{_LABEL}{_FOR_EACH_SOME}|'
    rf'{_FIRST}\s+(?:jest\s+)?silniejsze|'
    rf'{_FIRST}\s+(?:pociaga|implikuje)\s+(?:za soba\s+)?drugie|'
    r'\bw\s+pierwszym(?:\s+zdaniu)?\s+(?:jeden|ten\s+sam)\s+nauczyciel\s+uczy\s+wszystkich'
)
_COVERAGE = re.compile(
    r'\bkazdy(?:\s+uczen)?\s+ma\s+(?:(?:co\s+najmniej\s+jednego|jakiegos|swojego)\s+)?nauczyciela\b|'
    r'\bwszyscy\s+uczniowie\s+maja\s+(?:jakiegos\s+)?nauczyciela\b|'
    r'\bkazdego\s+ucznia\s+uczy\s+(?:co\s+najmniej\s+)?jeden\s+nauczyciel\b'
)
_FIRST_COVERAGE = re.compile(
    rf'(?:\bw\s+pierwszym\b(?:\s+zdaniu)?|{_FIRST}{_LABEL})\s*(?:{_COVERAGE.pattern})'
)
_NO_COMMON = re.compile(
    r'\bzaden\s+nauczyciel\b[^.!?;\n]{0,30}\bnie\s+uczy\s+(?:wszystkich|kazdego|obu)\b|'
    r'\bnie\s+ma\s+(?:jednej\s+|jednego\s+)?(?:osoby|nauczyciela)\s*,?\s*'
    r'(?:ktora\s+|ktory\s+)?(?:uczacej|uczacego|uczy\w*)\s+(?:wszystkich|kazdego|obu)\b'
)
_FAILED_EXAMPLE = re.compile(
    r'\bnie\s+ma\s+(?:zadnego|ani\s+jednego)\s+nauczyciela\b|'
    r'\b(?:ale|jednak|mimo\s+to)\s+jeden\s+nauczyciel\s+uczy\s+wszystkich\b'
)
_TWO_STUDENTS = re.compile(r'\b(?:dwoje|dwoch|dwie|2)\s+(?:uczniow|uczniowie|uczennice|dzieci)\b')
_DISJOINT_LESSONS = re.compile(
    r'\b([a-z]+)\s+uczy\s+(?:tylko|wylacznie)\s+([a-z]+),?\s+a\s+'
    r'([a-z]+)\s+(?:uczy\s+)?(?:tylko|wylacznie)\s+([a-z]+)\b'
)


def _quantifier_order(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).lower().replace(r'\forall', '∀').replace(r'\exists', '∃')
    if _REVERSED.search(body):
        return 0.0, 'odwrócona kolejność kwantyfikatorów lub implikacja'

    formulae = re.search(_FIRST + _LABEL + _FOR_EACH_SOME, body) and re.search(
        _SECOND + _LABEL + _SOME_FOR_EACH, body)
    per_student = _DEPENDENT.search(body) or _FIRST_COVERAGE.search(body)
    difference = bool(formulae or (per_student and _COMMON.search(body)))

    assignments = _DISJOINT_LESSONS.search(body)
    disjoint = bool(_TWO_STUDENTS.search(body) and assignments
                    and assignments[1] != assignments[3] and assignments[2] != assignments[4])
    counterexample = not _FAILED_EXAMPLE.search(body) and (
        disjoint or bool(_COVERAGE.search(body) and _NO_COMMON.search(body)))
    return (difference + counterexample) / 2, f'różnica / kontrprzykład: {difference}, {counterexample}'

_T: list[Task] = [
    Task(key='logika-u-kwantyfikatory', domain='logika',
             level=6,
             tags=[],
             title='Logika: kolejność kwantyfikatorów (U)',
             prompt='Zdania „dla każdego ucznia istnieje nauczyciel, który go uczy” i „istnieje nauczyciel, który uczy każdego ucznia” wyglądają podobnie. Wskaż różnicę i podaj, kiedy pierwsze jest prawdziwe, a drugie fałszywe.',
             max_tokens=1100,
              evaluator=_quantifier_order,
             solution='Różnica jest w KOLEJNOŚCI KWANTYFIKATORÓW. Pierwsze zdanie: dla każdego ucznia istnieje nauczyciel — każdy uczeń ma SWOJEGO, ale różni uczniowie mogą mieć różnych nauczycieli (∀∃). Drugie: istnieje JEDEN nauczyciel, TEN SAM dla wszystkich (∃∀). Drugie jest SILNIEJSZE: pociąga pierwsze, ale nie odwrotnie. Dlatego sytuacja szkolna może spełniać pierwsze (każdy ma jakiegoś nauczyciela), a nie spełniać drugiego (nie ma jednej osoby uczącej wszystkich) — i tylko wtedy drugie jest fałszywe. W logice kolejność kwantyfikatorów zmienia znaczenie, a nie tylko styl.', expect="""Różnica jest w KOLEJNOŚCI KWANTYFIKATORÓW. Pierwsze zdanie: dla każdego ucznia istnieje nauczyciel — każdy uczeń ma SWOJEGO, ale różni uczniowie mogą mieć różnych nauczycieli (∀∃). Drugie: istnieje JEDEN nauczyciel, TEN SAM dla wszystkich (∃∀). Drugie jest SILNIEJSZE: pociąga pierwsze, ale nie odwrotnie. Dlatego sytuacja szkolna może spełniać pierwsze (każdy ma jakiegoś nauczyciela), a nie spełniać drugiego (nie ma jednej osoby uczącej wszystkich) — i tylko wtedy drugie jest fałszywe. W logice kolejność kwantyfikatorów zmienia znaczenie, a nie tylko styl.""")
]


def fill() -> None:
    register(_T)
