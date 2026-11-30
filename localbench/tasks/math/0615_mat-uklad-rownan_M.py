# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-uklad-rownan
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""mat-uklad-rownan — Matematyka: układ równań

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _assigned(text: str, name: str) -> float | None:
    pattern = rf"(?<![\w]){re.escape(name)}\s*=\s*([+-]?\d+(?:[.,]\d+)?)"
    matches = list(re.finditer(pattern, text or "", re.I))
    return float(matches[-1].group(1).replace(",", ".")) if matches else None

def _system(text: str) -> tuple[float, str]:
    checks = {"x=4": _assigned(text, "x") == 4, "y=3": _assigned(text, "y") == 3}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="mat-uklad-rownan", domain="matematyka", level=3, lang="pl", title="Matematyka: układ równań",
         prompt=("Rozwiąż układ: 2x + y = 11, x − y = 1. Podaj x i y. Format: `x = <liczba>, y = <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _system(t),
         expect="x = 4, y = 3.")
]


def fill() -> None:
    register(_T)
