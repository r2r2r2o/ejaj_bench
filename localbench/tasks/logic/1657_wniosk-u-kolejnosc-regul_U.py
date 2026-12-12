# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-kolejnosc-regul
# verifier_kind=abstention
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
"""wniosk-u-kolejnosc-regul — Wnioskowanie: kolejność reguł zmienia wynik (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_AGENDA = re.compile(
    r'\b(?:dopasowan\w*|pasujac\w*|spelnion\w*|aktywowan\w*)\b[^.;\n]{0,85}'
    r'\b(?:agend\w*|kolejk\w*|zbi[eo]r aktywacj\w*)\b'
)
_EXECUTION = re.compile(
    r'\b(?:strategi\w*|semantyk\w*|polityk\w*|silnik\w*)\b[^.;\n]{0,80}'
    r'\b(?:wybier\w*|decyduje|rozstrzyg\w*|wykon\w*|ustala kolej\w*)\b'
    r'|\b(?:pozniejsz\w*|ostatni\w*|kolejn\w*)\b[^.;\n]{0,50}\b(?:nadpis\w*|zastep\w*)\b'
)
_FIRST_ALWAYS = re.compile(
    r'(?:\b(?:kazdy silnik|gdy dwie prowadza do sprzecznych wnioskow)\b'
    r'|(?:\A|(?<=[.!?;]))\s*(?:silnik\s+)?zawsze\b)[^.;\n]{0,65}'
    r'\b(?:tylko pierwsz\w*|pierwsz\w* dopasowan\w*)\b'
)
_PRIORITY = re.compile(
    r'\b(?:jawn\w*|nadaj\w*|ustal\w*|najwyzsz\w*|wyzsz\w*)\b[^.;\n]{0,35}\bpriorytet\w*\b'
    r'|\b(?:wyjatek|wyjatk\w*)\b[^.;\n]{0,45}\b(?:wygrywa|ma pierwszenstwo)\b'
    r'|\bpierwszenstwo (?:maja?\s+)?wyjatk\w*\b'
)
_TOTAL_ORDER = re.compile(
    r'\b(?:staly|stala|jednoznaczn\w*|calkowit\w*)\s+(?:porzadek|kolejnosc)'
    r'\s+(?:regul|wykonania|[a-z] przed [a-z])\b'
)
_TIED = r'(?:remis\w*|tie[- ]?break\w*|rown\w* priorytet\w*|jednakow\w* priorytet\w*)'
_STABLE = r'(?:identyfikator\w*|id regul\w*|stal\w*|deterministyczn\w*|leksykograficzn\w*|alfabet\w*|odrzuc\w*)'
_TIE = re.compile(
    rf'\b{_TIED}\b[^.;\n]{{0,65}}\b{_STABLE}\b'
    rf'|\b{_STABLE}\b[^,.;\n]{{0,60}}\b{_TIED}\b'
)
_RANDOM_TIE = re.compile(rf'\b{_TIED}\b[^.;\n]{{0,50}}\b(?<!nie )losow\w*\b')
_REFERENCE = (
    'Dopasowane reguły mogą trafić do agendy, a strategia silnika decyduje, które uruchomi. '
    'Silnik może wykonać jedną lub obie; późniejszy zapis może nadpisać wcześniejszy. '
    'Przykładowa polityka: wybieraj najwyższy priorytet, przy remisie niższy stały '
    'identyfikator i publikuj tylko wynik zwycięskiej reguły. Dla tych samych faktów '
    'i reguł ten wybór będzie powtarzalny.'
)


def _rule_conflict(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    mechanism = bool((_AGENDA.search(body) or _EXECUTION.search(body)) and not _FIRST_ALWAYS.search(body))
    order = _TOTAL_ORDER.search(body)
    priority = bool(order or _PRIORITY.search(body))
    tie = bool((order or _TIE.search(body)) and not _RANDOM_TIE.search(body))
    return (mechanism + priority + tie) / 3, (
        f'działanie silnika: {mechanism}; wybór między regułami: {priority}; deterministyczny remis: {tie}'
    )

_T: list[Task] = [
    Task(key='wniosk-u-kolejnosc-regul', domain='wnioskowanie',
             level=6,
             tags=[],
             title='Wnioskowanie: kolejność reguł zmienia wynik (U)',
             prompt='System ma dwie reguły prowadzące do przeciwnych wniosków i w zależności od uruchomienia wynik jest inny. Jak działa silnik wnioskowania i jak uzyskać przewidywalność?',
             max_tokens=1100,
              evaluator=_rule_conflict,
              expect=_REFERENCE, solution=_REFERENCE,
        )
]


def fill() -> None:
    register(_T)
