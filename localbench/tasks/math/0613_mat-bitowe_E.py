# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-bitowe
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""mat-bitowe — Matematyka: systemy liczbowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _binary(text: str) -> tuple[float, str]:
    # Liczba po każdej etykiecie jest czytana w całości, bez prefiksów.
    values = {}
    for m in re.finditer(r"(?<!\d)([123])\s*\)\s*([+-]?\d+)(?![\d.,]\d)", text or ""):
        values[m.group(1)] = m.group(2)
    checks = {"45": values.get("1") == "45", "101101": values.get("2") == "101101",
              "255": values.get("3") == "255"}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="mat-bitowe", domain="matematyka", level=2, lang="pl", title="Matematyka: systemy liczbowe",
         prompt=("Podaj: 101101₂ w dziesiętnym, 45₁₀ w binarnym, 0xFF w dziesiętnym. Format: "
                 "`1) X, 2) Y, 3) Z`."),
         max_tokens=450,
         evaluator=lambda t, _=(""): _binary(t),
         expect="1) 45, 2) 101101, 3) 255.")
]


def fill() -> None:
    register(_T)
