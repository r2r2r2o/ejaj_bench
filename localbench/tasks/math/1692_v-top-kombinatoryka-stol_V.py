# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-kombinatoryka-stol
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""v-top-kombinatoryka-stol — Matematyka: 8 osób przy okrągłym stole, dwie nie obok siebie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import number_is, Task, register
from localbench.util import fold_diacritics

_BASE = number_is(3600)
# Liczba przy etykiecie z dopisaną alternatywą („3600 lub 7200”) nie jest wynikiem.
_ALTERNATIVE = re.compile(r'\bukladow\s*[:=]\s*\d[\d\s.,]*?(?:\s*\(?\s*|\s*,\s*)'
                          r'(?:lub|albo|czy|ewentualnie|or)\s+\d')


def _seating(text: str, ref: str = '') -> tuple[float, str]:
    """`Układów: 3600` jak `number_is`, ale bez alternatywnego wyniku przy etykiecie."""
    body = fold_diacritics(presentation_text(text)).casefold()
    if _ALTERNATIVE.search(body):
        return 0.0, 'alternatywa przy etykiecie `Układów:`'
    return _BASE(text, ref)


_seating.params = _BASE.params  # type: ignore[attr-defined]  # register() wiąże etykietę

_T: list[Task] = [
    Task(key="v-top-kombinatoryka-stol", domain="matematyka", level=5,
             title="Matematyka: 8 osób przy okrągłym stole, dwie nie obok siebie",
             prompt=(
                 "Na ile sposobów można posadzić 8 osób przy okrągłym stole, jeśli dwie konkretne "
                 "osoby NIE mogą siedzieć obok siebie? Układy utożsamiamy przy obrocie stołu. "
                 "Format: `Układów: <liczba>`"
             ),
             max_tokens=700,
             evaluator=_seating,
             expect="3600. Wszystkich ustawień przy okrągłym stole jest (8−1)! = 5040. "
                    "Zakazanych (te dwie obok siebie): sklejamy je w parę — (7−1)! · 2 = 1440. "
                    "Zostaje 5040 − 1440 = 3600.",
             solution="Układów: 3600")
]


def fill() -> None:
    register(_T)
