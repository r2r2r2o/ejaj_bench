# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-wartosc-null
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""yaml-v-wartosc-null — YAML: pusto, null i tylda (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_NULL = r'(?:null\w*|none|nil)'
_EQUIVALENT = re.compile(
    rf'\b(?:wszystkie\s+trzy|te trzy|kazdy z tych zapisow)\b[^.;\n]{{0,85}}'
    rf'\b(?<!nie )(?:oznacz\w*|daja|daje|interpreto\w*|odczytan\w*|reprezent\w*|to(?:\s+wartosc)?)'
    rf'\s+(?:jako\s+)?{_NULL}\b'
)
_FORMS = re.compile(
    rf'\bklucz\s*:\s*(?=[,;)])[^.\n]{{0,100}}\bklucz\s*:\s*(?:null|~)'
    rf'[^.\n]{{0,100}}\bklucz\s*:\s*(?:null|~)[^.\n]{{0,75}}\b(?:rownowazn\w*|{_NULL})\b'
)
_FORM_ASSERTION = re.compile(
    rf'\b[\w.-]+:[ \t]*(?P<form>null\b|~)?[ \t]*(?:[–—→]|=>|oznacza\b)'
    rf'[^.;\n]{{0,25}}\b{_NULL}\b'
)
_AS_STRING = re.compile(
    r'\bklucz\s*:\s*(?:null\b|~|(?=[,;)])|\s)\s+(?:to|oznacza|jest)(?:\s+jednak)?\s+'
    r'(?:pust\w*\s+(?:napis\w*|lancuch\w*)|["\']{2})'
)
_MISSING = re.compile(
    r'\b(?:nie ma (?:go |klucza |pola )?w (?:mapie|slowniku)|nie nalezy\b|'
    r'nieobecn\w* klucz\w*|brak (?:klucz\w*|pol[ae]))\b'
)
_EMPTY = re.compile(r'\b(?:pust\w* (?:napis\w*|lancuch\w*|string\w*)|napis\w* o (?:zerowej|dlugosci 0))\b')
_VALUE = re.compile(r'''(?:""|'')|\b(?:jest (?:nadal )?obecn\w*|klucz istnieje|obecn\w* klucz\w*)\b''')
_CONFLATION = re.compile(
    r'\b(?<!nie )(?:to (?:ta sama|to samo)|sa rownowazne|jest rownowazn\w*)\b'
)
_MEMBERSHIP = re.compile(
    r'''(?<!\w)(?:["']?(?:klucz|key)["']?\s+(?:not\s+)?in\s+\w+'''
    r'|\b(?:containskey|haskey|hasown|hasownproperty)\s*\('
    r'|\b(?:sprawdz\w*|badaj)\s+(?:najpierw\s+)?obecnosc\s+(?:klucza|pola)\b)'
)
_SENTINEL = re.compile(r'\.get\s*\([^,\n)]+,\s*(?:sentinel\w*|znacznik\w*|marker\w*|missing)\s*\)')
_REFERENCE = (
    'W schemacie Core wszystkie trzy zapisy oznaczają null, a klucz pozostaje w mapie. '
    'Brak klucza oznacza, że nie ma go w mapie; dla pustego napisu `""` klucz jest obecny. '
    'Użyj `"klucz" in mapa` albo `mapa.get("klucz", znacznik)` z unikatowym znacznikiem. '
    'Samo `mapa.get("klucz")` zwraca `None` zarówno przy braku klucza, jak i dla null.'
)


def _yaml_null(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = re.split(r'[.;!?\n]+', body)
    conflates = any(_MISSING.search(clause) and _EMPTY.search(clause) and _CONFLATION.search(clause)
                    for clause in clauses)
    separate_forms = {match['form'] for match in _FORM_ASSERTION.finditer(body)} == {None, 'null', '~'}
    equivalent = bool((_EQUIVALENT.search(body) or _FORMS.search(body) or separate_forms)
                      and not _AS_STRING.search(body))
    empty = bool(not conflates and _MISSING.search(body) and _EMPTY.search(body) and _VALUE.search(body))
    presence = bool(_MEMBERSHIP.search(body) or _SENTINEL.search(body))
    return (equivalent + empty + presence) / 3, (
        f'równoważność form null: {equivalent}; pusty napis a brak: {empty}; test obecności klucza: {presence}'
    )

_T: list[Task] = [
    Task(key="yaml-v-wartosc-null", domain="yaml", level=5, tags=["statyczna"],
             title="YAML: pusto, null i tylda (very hard)",
             prompt=(
                 "W pliku widzisz `klucz:` bez wartości, gdzie indziej `klucz: null` i `klucz: ~`. "
                 "Czy te trzy przypadki znaczą to samo? Jak odróżnić nieobecność od wartości "
                 "zerowej długości?"
             ),
             max_tokens=600,
              evaluator=_yaml_null,
              expect=_REFERENCE, solution=_REFERENCE)
]


def fill() -> None:
    register(_T)
