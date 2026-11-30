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

from localbench.tasks import Task, register
import re

def _bitops(text: str) -> tuple[float, str]:
    want = {"and": 2, "or": 15, "xor": 13, "shl": 22}
    hits, notes = 0, []
    for label, value in want.items():
        matches = list(re.finditer(rf"(?<![\w]){label}\s*[:=]\s*([+-]?\d+)(?![\d]|[.,]\d)", text or "", re.I))
        ok = bool(matches and int(matches[-1].group(1)) == value)
        hits += ok
        notes.append(f"{label}={'ok' if ok else 'NIE'}")
    return hits / 4, " | ".join(notes)

_T: list[Task] = [
    Task(key="log-bitowe-maska", domain="logika", level=2, lang="pl",
         title="Logika bitowa: maski i przesunięcia",
         prompt=("Dla x = 0b1011 (11) podaj wyniki: x & 0b0110, x | 0b0110, x ^ 0b0110, x << 1. "
                 "Format: `and: A, or: B, xor: C, shl: D` (liczby dziesiętne)."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _bitops(t),
         expect="and: 2, or: 15, xor: 13, shl: 22.")
]


def fill() -> None:
    register(_T)
