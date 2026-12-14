# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-zarowka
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""v-top-zarowka — Logika: żarówka i dzielniki (ekstremalne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION
from localbench.util import fold_diacritics

_BASE = number_is(10)
# Karta 145 core-v1: liczba ŚWIECĄCYCH żarówek z ostatniego stwierdzenia („świeci N”, „N żarówek”).
_LIT = re.compile(r'\bswiec\w*(?:\s+sie)?(?:\s+na\s+koncu)?\s*[:=]?\s*(?P<a>\d+)\b|\b(?P<b>\d+)\s+zarow\w*')


def _lit_bulbs(text: str, reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text or '')).casefold()
    if ALTERNATIVE.search(body):
        return 0.0, 'alternatywny wynik („X lub Y”)'
    corrections = [c for c in CORRECTION.finditer(body) if re.search(r'\d', body[c.end():])]
    if corrections:
        body = body[corrections[-1].end():]
    claims = list(_LIT.finditer(body))
    if claims:
        value = int(claims[-1].group('a') or claims[-1].group('b'))
        return (1.0, 'świeci 10') if value == 10 else (0.0, f'świeci {value}, oczekiwano 10')
    return _BASE(body, reference)


_lit_bulbs.params = _BASE.params  # type: ignore[attr-defined]  # register() i v3 czytają je z evaluatora


_T: list[Task] = [
    Task(key="v-top-zarowka", domain="logika", level=5,
             title="Logika: żarówka i dzielniki (ekstremalne)",
             prompt=(
                 "W korytarzu jest 100 żarówek, wszystkie zgaszone. Przechodzi 100 osób: "
                 "osoba k zmienia stan każdej żarówki, której numer jest podzielny przez k. "
                 "Ile żarówek świeci się na końcu?"
             ),
             max_tokens=700,
             evaluator=_lit_bulbs,
             expect="10. Żarówka n zmienia stan tyle razy, ile ma dzielników. Świeci się, gdy "
                    "liczba dzielników jest nieparzysta — a to zachodzi tylko dla KWADRATÓW: "
                    "1, 4, 9, 16, 25, 36, 49, 64, 81, 100.",
             solution="Świeci: 10")
]


def fill() -> None:
    register(_T)
