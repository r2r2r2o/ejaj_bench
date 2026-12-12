# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-bitowe-maska
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""log-bitowe-maska — Logika bitowa: maski i przesunięcia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import agreed, labelled_values
from localbench.tasks import Task, register
from localbench.util import is_global_flip


_RESULTS = {'and': 2, 'or': 15, 'xor': 13, 'shl': 22}
_DECIMAL = re.compile(r'[+-]?\d{1,40}')


def _decimal(value: str) -> int | None:
    return int(value) if _DECIMAL.fullmatch(value) else None


def _bitops(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    fields = labelled_values(text, tuple(_RESULTS), inline_comma=True)
    hits, notes = 0, []
    for label, value in _RESULTS.items():
        ok = agreed(fields.get(label, []), _decimal) == value
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / len(_RESULTS), " | ".join(notes)

_T: list[Task] = [
    Task(key="log-bitowe-maska", domain="logika", level=2, lang="pl",
         title="Logika bitowa: maski i przesunięcia",
         prompt=("Dla x = 0b1011 (11) podaj wyniki: x & 0b0110, x | 0b0110, x ^ 0b0110, x << 1. "
                 "Format: `and: A, or: B, xor: C, shl: D` (liczby dziesiętne)."),
         max_tokens=300,
          evaluator=_bitops,
         expect="and: 2, or: 15, xor: 13, shl: 22.")
]


def fill() -> None:
    register(_T)
