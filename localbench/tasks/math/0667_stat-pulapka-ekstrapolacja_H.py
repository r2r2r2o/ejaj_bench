# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-pulapka-ekstrapolacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""stat-pulapka-ekstrapolacja — Pułapka: regresja i ekstrapolacja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_REASONS = tuple(map(re.compile, (
    r'\b(?:poza zakres\w* (?:obserwacj\w*|dany\w*|proby|uczenia)|nie widzial\w* (?:tych lat|tak odlegl\w*|dany\w*))\b',
    r'\b(?:nieliniow\w* (?:trend\w*|sprzedaz\w*|zalezn\w*)|(?:moze|moga)\b[^.;\n]{0,35}\bnasyci\w*|'
    r'nasycen\w* rynku|granic\w* nasycen\w*|(?:przewid\w*|daj\w*) (?:ujemn\w* sprzedaz\w*|nieograniczon\w* wzrost\w*))\b',
    r'\b(?:zmieni\w* (?:sie\s+)?(?:regulacj\w*|rynek|warunk\w*|trend\w*|cen\w*|popyt\w*)'
    r'|(?:zmian\w* strukturaln\w*|szok\w*)\b[^.;\n]{0,45}\b(?:zmieni\w*|wplyn\w*|odwroc\w*|moze|moga))\b',
    r'\b(?:niepewnosc|blad)\b[^.;\n]{0,55}\b(?:rosn\w*|wzrast\w*|kumul\w*)\b[^.;\n]{0,40}\b(?:horyzont\w*|czas\w*)\b',
)))
_SAFEGUARD = re.compile(
    r'\b(?:backtest\w*|walid\w*|testuj\w*)\b[^.;\n]{0,70}\b(?:pozniejsz\w*|historyczn\w*|odlozon\w*|'
    r'poza prob\w*|czasow\w*|kroczac\w*)\b'
    r'|\b(?:ogranicz\w*|skroc\w*|krotsz\w*)\b[^.;\n]{0,65}\b(?:prognoz\w*|horyzont\w*)\b'
    r'|\b(?:nie ekstrapol\w*|nie wykracz\w*)\b[^.;\n]{0,50}\b(?:daleko|poza zakres\w*|poza horyzont\w*)\b'
    r'|\b(?:raportuj\w*|wyznacz\w*|podaj\w*)\b[^.;\n]{0,35}\bprzedzial\w* (?:predykcj\w*|prognostyczn\w*)\b'
)
_REFERENCE = (
    'Rok 2035 leży poza zakresem danych, więc nie mamy obserwacji potwierdzających przebieg trendu na tym odcinku. '
    'Niezależnie od tego rynek może się nasycić, czego nie odda model utrzymujący stałe tempo wzrostu. '
    'Zabezpieczenie: ogranicz horyzont prognozy do tego, który daje użyteczne wyniki w czasowym backteście.'
)


def _extrapolation(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    reasons = min(2, sum(bool(pattern.search(body)) for pattern in _REASONS))
    safeguard = bool(_SAFEGUARD.search(body))
    return (reasons + safeguard) / 3, f'odrębne przyczyny: {reasons}/2; zabezpieczenie: {safeguard}'

_T: list[Task] = [
    Task(key="stat-pulapka-ekstrapolacja", domain="statystyka", level=4, lang="pl", tags=["edge"],
         title="Pułapka: regresja i ekstrapolacja",
         prompt=("Model liniowy dopasowany do lat 2015-2025 przewiduje sprzedaż na 2035. Dlaczego wynik bywa "
                 "bezsensowny? Podaj dwa powody i jedno zabezpieczenie."),
         max_tokens=400,
          evaluator=_extrapolation, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
