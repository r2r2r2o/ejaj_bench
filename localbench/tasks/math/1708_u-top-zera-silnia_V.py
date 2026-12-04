# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-zera-silnia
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""u-top-zera-silnia — Matematyka: ile zer na końcu 100!

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_LABEL = re.compile(r'^\s*(?:[-*•]\s+)?zer\s*:', re.I)
_COUNT = re.compile(
    r'\b(?:ma|jest|wynosi|to|otrzymujemy)\s+(?:tylko\s+|dokladnie\s+)?'
    r'(?P<before>[+-]?\d{1,40})\s+zer(?:a|o)?\b'
    r'|\bliczba\s+zer(?:\s+na\s+koncu)?\s*(?:wynosi\s+|to\s+|[:=]\s*)'
    r'(?P<after>[+-]?\d{1,40})(?![\w/]|[.,]\d|\s*[/+·*−-]|\s+razy\b)'
)


def _eval_zeros(text: str, _ref: str) -> tuple[float, str]:
    lines = presentation_text(text).splitlines()
    if not lines or not re.fullmatch(r'zer\s*:\s*\+?0*24\s*\.?', lines[-1].strip(), re.I):
        return 0.0, "wymagany poprawny wynik w ostatnim wierszu w formacie Zer: <liczba>"
    if any(_LABEL.match(line) for line in lines[:-1]):
        return 0.0, "podano więcej niż jedno pole Zer"
    for line in lines[:-1]:
        body = fold_diacritics(line.casefold())
        # Sprawdź jawny konkurencyjny wynik, nie liczby pośrednie ani wzory.
        for claim in _COUNT.finditer(body):
            if re.search(r'\bnie\s*$', body[:claim.start()]):
                continue
            if int(claim['before'] or claim['after']) != 24:
                return 0.0, "uzasadnienie podaje inną liczbę zer"
    return 1.0, "poprawna liczba zer"

_T: list[Task] = [
    Task(key="u-top-zera-silnia", domain="matematyka", level=5,
             title="Matematyka: ile zer na końcu 100!",
             prompt=(
                 "Ile zer na końcu ma zapis dziesiętny liczby 100! (silnia)? "
                 "Podaj jeden wynik w ostatnim wierszu: `Zer: <liczba>`."
             ),
             max_tokens=400,
             evaluator=_eval_zeros,
             expect="24. Zera biorą się z par 2·5, a piątek jest mniej: 100/5 + 100/25 "
                    "= 20 + 4 = 24. Pułapka: podać 20 i pominąć wielokrotności 25.",
             solution="Zer: 24")
]


def fill() -> None:
    register(_T)
