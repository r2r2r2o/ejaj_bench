# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-wielopoziomowy-warunek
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
"""instr-u-wielopoziomowy-warunek — Instrukcje: warunki zależne od wyniku (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_NUMBER = r'(?:\d{1,20}|dwie|trzy|cztery|piec|szesc)'
_COUNT = re.compile(rf'\b(?:({_NUMBER})\s+(?:liter\w*|znak\w*)|liczba liter\s*[:=]\s*({_NUMBER}))\b')
_LETTER_LIST = re.compile(rf'\bk\s*,\s*o\s*,\s*t\s*(?:[→⇒=]|->)\s*({_NUMBER})\b')
_PARITY = re.compile(r'\b(nie\s+(?:jest\s+)?parzyst\w*|nieparzyst\w*|parzyst(?!osc\b)\w*)\b')
_BRANCH = re.compile(
    r'\b(?:odpowiedz|odpowiadam|wynik|galaz|czyli|wypada|daje|piszemy|zgodnie z poleceniem)'
    r'\s*[:—=-]?\s*[„"«]?(tak|nie)\b'
    r'|^\s*[„"«]?(tak|nie)[”"»]?\s*$'
)
_ALTERNATIVE = re.compile(r'\b(?:tak|nie)\b[”"»]?\s*(?:albo|lub|/)\s*[„"«]?(?:tak|nie)\b')
_PITFALL = re.compile(
    r'\b(?:pomin\w*|przeskak\w*|pomij\w*|blad)\b[^.;\n]{0,40}\b(?:liczen\w*|policzen\w*)\b'
    r'|\b(?:odwroc\w*|zamian\w*|zamien\w*|myli\w*|pomyli\w*|pomij\w*)\b[^.;\n]{0,40}\b(?:warun\w*|gal\w*|parzyst\w* z nieparzyst\w*)\b'
    r'|\b(?:bledn\w*|omylkow\w*|zle)\b[^.;\n]{0,30}\b(?:policz\w*|zlicz\w*|ocen\w* parzystosc)\b'
    r'|\blicz\w* (?:wyraz\w*|slow\w*) zamiast liter\b'
    r'|\bbledn\w*\s+uzna\w*[^.;\n]{0,35}\b(?:3|trzy)\s+za parzyst\w*\b'
)
_ERROR_CUE = re.compile(r'\b(?:blad|bledn\w*|omylk\w*|pomylk\w*|pulap\w*|myl\w*|pomin\w*)\b')


def _warunek_kot(text: str, _reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    body = re.sub(r'\bczy [^?\n]{0,35}\bjest parzyst\w*\?\s*nie\b', 'liczba nie jest parzysta', body)
    counts = set(_LETTER_LIST.findall(body))
    parities = set()
    branches = set()
    pitfall = False
    for step in re.split(r'[.;!?\n→⇒]|->', body):
        error = _PITFALL.search(step)
        if error:
            pitfall = True
        if _ERROR_CUE.search(step) and error:
            continue
        counts.update(left or right for left, right in _COUNT.findall(step))
        parity_step = re.split(r'\b(?:warunek|jesli|jezeli)\b', step, maxsplit=1)[0]
        parities.update(value.startswith('nie') for value in _PARITY.findall(parity_step))
        branches.update(labelled or bare for labelled, bare in _BRANCH.findall(step))
        if _ALTERNATIVE.search(step):
            branches.update(('tak', 'nie'))
    count = bool(counts) and counts <= {'3', 'trzy'}
    odd = parities == {True}
    answer = branches == {'nie'}
    return (count + odd + answer + pitfall) / 4, (
        f'liczba liter: {count}; nieparzystość: {odd}; gałąź NIE: {answer}; konkretna pułapka: {pitfall}'
    )

_T: list[Task] = [
    Task(key="instr-u-wielopoziomowy-warunek", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: warunki zależne od wyniku (ultra hard)",
             prompt=(
                 "Polecenie: „podaj liczbę liter w słowie KOT; jeśli jest parzysta, napisz TAK, "
                 "w przeciwnym razie NIE”. Wykonaj krok po kroku i wskaż, gdzie ludzie się mylą."
             ),
             max_tokens=700,
             evaluator=_warunek_kot,
             solution=(
                 "Krok pierwszy: słowo KOT ma TRZY litery (K–O–T). Krok drugi: TRZY to liczba "
                 "NIEPARZYSTA, więc warunek „jeśli jest parzysta” nie jest spełniony. Krok trzeci: "
                 "wypada gałąź „w przeciwnym razie”, czyli odpowiedź NIE. Ludzie MYLĄ się, "
                 "przeskakując krok liczenia albo odwracając warunek — a wystarczy jedno "
                 "potknięcie, żeby dać odwrotną odpowiedź."
             ),
             expect="KOT = 3 litery → nieparzysta → odpowiedź NIE. Błąd z pominięcia kroku liczenia.")
]


def fill() -> None:
    register(_T)
