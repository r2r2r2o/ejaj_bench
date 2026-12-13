# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-godzina
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""mat-godzina — Arytmetyka czasu

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_TIME = re.compile(r'(?<![\d:.])([01]?\d|2[0-3])[:.]([0-5]\d)(?![\d:.]?\d)')
_GIVEN = {(14, 45), (2, 50)}  # dane z polecenia: odjazd i czas jazdy
_NEGATED = re.compile(r'(?:\bnie|\bzamiast|\bnot|\binstead of)\W*$')
_ALTERNATIVE = re.compile(r'(?:\blub|\balbo|\bczy|\bor)\W*$')
_ALTERNATIVE_AFTER = re.compile(r'^\W*(?:lub|albo|czy|or)\W+\d')


def _arrival(text: str, _ref: str = '') -> tuple[float, str]:
    """Ostatnia niezanegowana godzina spoza danych to odpowiedź; musi to być 17:35."""
    body = fold_diacritics(presentation_text(text)).casefold()
    answers = []
    for match in _TIME.finditer(body):
        value = (int(match.group(1)), int(match.group(2)))
        if value in _GIVEN or _NEGATED.search(body[max(0, match.start() - 12):match.start()]):
            continue
        answers.append((match, value))
    if not answers:
        return 0.0, 'brak godziny przyjazdu'
    match, value = answers[-1]
    if value != (17, 35):
        return 0.0, f'ostatnia podana godzina {value[0]}:{value[1]:02d}, oczekiwano 17:35'
    if (_ALTERNATIVE.search(body[max(0, match.start() - 12):match.start()])
            or _ALTERNATIVE_AFTER.search(body[match.end():match.end() + 12])):
        return 0.0, '17:35 podane jako jedna z alternatyw'
    return 1.0, 'godzina przyjazdu: 17:35'


_T: list[Task] = [
    Task(
        key="mat-godzina", domain="matematyka", level=1,
        title="Arytmetyka czasu",
        prompt=(
            "Pociąg wyjeżdża o 14:45 i jedzie 2 godziny 50 minut. O której godzinie przyjeżdża?\n"
            "Podaj samą godzinę w formacie 24-godzinnym, np. `12:00`."
        ),
        max_tokens=150,
        evaluator=_arrival,
        expect="17:35",
    )
]


def fill() -> None:
    register(_T)
