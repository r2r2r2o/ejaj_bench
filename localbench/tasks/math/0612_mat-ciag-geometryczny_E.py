# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-ciag-geometryczny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-ciag-geometryczny — Matematyka: ciąg geometryczny

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _assigned(text: str, name: str) -> float | None:
    pattern = rf"(?<![\w]){re.escape(name)}\s*=\s*([+-]?\d+(?:[.,]\d+)?)"
    matches = list(re.finditer(pattern, text or "", re.I))
    return float(matches[-1].group(1).replace(",", ".")) if matches else None

def _geometric(text: str) -> tuple[float, str]:
    q = _assigned(text, "q")
    return (1.0, "q = 2") if q == 2 else (0.0, "oczekiwano q = 2")

_T: list[Task] = [
    Task(key="mat-ciag-geometryczny", domain="matematyka", level=2, lang="pl", title="Matematyka: ciąg geometryczny",
         prompt=("W ciągu geometrycznym a2 = 6, a5 = 48. Ile wynosi iloraz q? Format: `q = <liczba>`."),
         max_tokens=350,
         evaluator=lambda t, _="": _geometric(t),
         expect="q = 2 (6·q³ = 48 → q³ = 8).")
]


def fill() -> None:
    register(_T)
