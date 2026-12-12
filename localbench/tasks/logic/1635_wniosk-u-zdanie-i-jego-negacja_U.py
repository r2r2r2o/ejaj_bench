# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-zdanie-i-jego-negacja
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
"""wniosk-u-zdanie-i-jego-negacja — Wnioskowanie: zdanie i jego negacja są sprzeczne z faktami (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_TRUTH = re.compile(
    r'(?<![\w¬~!])([pq])(?:\s*=\s*[a-z]\s*[∨∧]\s*[a-z])?'
    r'(?:\s*:\s*[„«"][^”»"\n]{1,100}[”»"]\s*[–—-])?\s*(?:(?:jest|to)\s+|[:=]\s*|\s+)'
    r'(?P<value>prawd(?:a|ziw\w*)|falsz\w*|[01])\b'
)
_LAW = re.compile(
    r'\b(?:negacj\w*|zaprzeczeni\w*)\s+(?:alternatyw\w*|(?:zdani\w*|formul\w*)\s+z\s+[„«"]?lub\b)'
    r'[^.;\n]{0,90}\b(?:koniunkcj\w*\s+zaprzeczen\w*|ob[au]\s+(?:warunk\w*|skladni\w*)\b'
    r'[^.;\n]{0,35}\bfalsz\w*|ani\b[^.;\n]{0,25}\bani\b)'
)
_SYMBOLIC_LAW = re.compile(r'¬\s*\(\s*([a-z])\s*[∨|]\s*([a-z])\s*\)\s*(?:=|≡|⇔)\s*¬\s*\1\s*[∧&]\s*¬\s*\2\b')
_COUNTERMODEL = re.compile(
    r'\b(?:dw[oou]ch prawdziw\w*|ob[au] (?:warunk\w*|skladnik\w*|liczb\w*)\b[^.;\n]{0,25}'
    r'\b(?:prawdziw\w*|parzyst\w*))\b[^.;\n]{0,100}'
    r'\b(?:oba zdania|alternatyw\w*[^.;\n]{0,40}koniunkcj\w*|p i q)\s+(?:sa|beda)\s+prawdziw\w*\b'
)
_ODD = r'(?:jest\s+)?(?:nieparzyst\w*|nie (?:jest\s+)?parzyst\w*)'
_FIRST = rf'(?:liczba\s+)?7\s+{_ODD}'
_SECOND = rf'(?:liczba\s+)?8\s+{_ODD}'
_NEGATION = re.compile(
    rf'\b(?:{_FIRST}\s+(?:i|oraz|∧)\s+{_SECOND}|{_SECOND}\s+(?:i|oraz|∧)\s+{_FIRST})\b'
    r'|\b(?:7 (?:i|oraz) 8|8 (?:i|oraz) 7)\s+(?:sa nieparzyst\w*|nie sa parzyst\w*)\b'
    r'|\bani (?:liczba )?(?:7,?\s+ani (?:liczba )?8|8,?\s+ani (?:liczba )?7)\s+nie jest parzyst\w*\b'
    r'|¬\s*parzyst\w*\(\s*7\s*\)\s*[∧&]\s*¬\s*parzyst\w*\(\s*8\s*\)'
)
_NOT_A_NEGATION = re.compile(
    rf'\b(?:negacj\w*|zaprzeczeni\w*)\s+p\b\s*(?::|=|jest|to)\s*(?:jednak\s+)?'
    rf'(?:(?:zdanie\s+)?q\b|{_FIRST}\s+lub\s+{_SECOND}\b)'
)
_REFERENCE = (
    'P jest prawdziwe, bo 8 jest parzysta. Q jest fałszywe, bo 7 nie jest parzysta. '
    'Dla dwóch prawdziwych składników zarówno alternatywa, jak i koniunkcja są prawdziwe, '
    'więc te formuły nie mogą być negacjami. Negacja P: ani 7, ani 8 nie jest parzysta. '
    'To prawo de Morgana: negacja alternatywy to koniunkcja zaprzeczeń.'
)


def _truth_and_negation(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    for token, symbol in ((r'\neg', '¬'), (r'\lnot', '¬'), (r'\lor', '∨'), (r'\vee', '∨'),
                          (r'\land', '∧'), (r'\wedge', '∧'), (r'\equiv', '≡'), (r'\iff', '⇔')):
        body = body.replace(token, symbol)
    verdicts: dict[str, set[bool]] = {'p': set(), 'q': set()}
    for match in _TRUTH.finditer(body):
        if not re.search(r'\b[pq]\s+(?:i|lub)\s*$', body[max(0, match.start() - 15):match.start()]):
            verdicts[match[1]].add(match['value'].startswith('prawd') or match['value'] == '1')
    p = verdicts['p'] == {True}
    q = verdicts['q'] == {False}
    valid_distinction = not _NOT_A_NEGATION.search(body)
    reason = bool(valid_distinction and (_LAW.search(body) or _SYMBOLIC_LAW.search(body) or _COUNTERMODEL.search(body)))
    negation = bool(valid_distinction and _NEGATION.search(body))
    return (p + q + reason + negation) / 4, f'P: {p}; Q: {q}; różnica formuł: {reason}; negacja P: {negation}'

_T: list[Task] = [
    Task(key="wniosk-u-zdanie-i-jego-negacja", domain="wnioskowanie",
             level=6,
             title="Wnioskowanie: zdanie i jego negacja są sprzeczne z faktami (U)",
             prompt=(
                 "Wiadomo, że dokładnie jedno z dwóch zdań jest prawdziwe:\n"
                 "  P: „Liczba 7 jest parzysta lub liczba 8 jest parzysta”.\n"
                 "  Q: „Liczba 7 jest parzysta i liczba 8 jest parzysta”.\n"
                 "Sprawdź oba, a potem wyjaśnij, dlaczego wersja z „lub” i wersja z „i” nie są "
                 "swoimi negacjami — i jak wygląda prawdziwa negacja zdania P."
             ),
             max_tokens=1000,
              evaluator=_truth_and_negation, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
