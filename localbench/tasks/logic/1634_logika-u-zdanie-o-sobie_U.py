# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-u-zdanie-o-sobie
# verifier_kind=consistency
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
"""logika-u-zdanie-o-sobie — Logika: zdanie, które mówi o własnej prawdziwości (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# Pole to etykieta na początku linii (albo po przecinku/średniku) i pierwszy wyraz wartości;
# dopisek w nawiasie lub kropka nie zmieniają wartości, alternatywa („F lub P”) ją unieważnia.
_FIELD = re.compile(r'(?:^|[,;|])[ \t>*•-]*(dla\s+p|dla\s+f|liczba\s+zgodnych\s+przypisan)\s*[:=]'
                    r'[ \t]*([^\n,;|]*)', re.M)
_ALTERNATIVE = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b|/')
_TRUTH = {'p': True, '1': True, 'prawda': True, 'prawdziwa': True, 'prawdziwe': True, 'true': True,
          'f': False, '0': False, 'falsz': False, 'falszywa': False, 'falszywe': False, 'false': False}
_COUNTS = {'0': 0, 'zero': 0, '1': 1, 'jeden': 1, 'jedno': 1, '2': 2, 'dwa': 2, 'oba': 2}


def _value(raw: str, table: dict):
    raw = raw.strip()
    if _ALTERNATIVE.search(raw):
        return None
    word = re.match(r'[a-z0-9]+', raw)
    return table.get(word.group(0)) if word else None


def _liar_assignments(text: str, reference: str = '') -> tuple[float, str]:
    """Każdy przypadek po 0,25; liczba 0 za 0,5, ale tylko gdy wynika z obu poprawnych przypadków."""
    body = fold_diacritics(presentation_text(text)).casefold()
    fields: dict[str, set] = {}
    for label, raw in _FIELD.findall(body):
        table = _COUNTS if label.startswith('liczba') else _TRUTH
        fields.setdefault(re.sub(r'\s+', ' ', label), set()).add(_value(raw, table))
    # Pole podane kilka razy z różnymi wartościami (poprawka, sprzeczność) się nie liczy.
    value = {label: next(iter(values)) if len(values) == 1 else None for label, values in fields.items()}
    cases = (value.get('dla p') is False) + (value.get('dla f') is True)
    has_count = cases == 2 and value.get('liczba zgodnych przypisan') == 0
    return 0.25 * cases + 0.5 * has_count, f'poprawne przypadki={cases}/2 | liczba zgodnych przypisań={has_count}'

_T: list[Task] = [
    Task(key="logika-u-zdanie-o-sobie", domain="logika",
             level=6,
             title="Logika: zdanie, które mówi o własnej prawdziwości (U)",
             prompt=(
                 "Zdanie Z brzmi: „To zdanie jest fałszywe albo 2 + 2 = 5”. W logice klasycznej "
                 "oblicz wartość treści tego zdania osobno przy założeniu, że Z przypisano P (prawdę) "
                 "i że przypisano mu F (fałsz). Policz, w ilu przypadkach obliczona wartość jest zgodna "
                 "z przypisaną. Podaj trzy linie: `Dla P: <wartość treści>`, `Dla F: <wartość treści>`, "
                 "`Liczba zgodnych przypisań: <liczba>`. Wartości oznacz P/F, 1/0 lub zapisz słownie."
             ),
             max_tokens=1100,
             evaluator=_liar_assignments,
             solution="Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 0", expect="""Dla P: F
Dla F: P
Liczba zgodnych przypisań: 0""")
]


def fill() -> None:
    register(_T)
