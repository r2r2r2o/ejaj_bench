# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-pierwiastek-h2o
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""basic-pierwiastek-h2o — Wiedza: wzór chemiczny

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _h2o(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"wzór H2O": ("h2o" in body.replace("₂", "2") or "h₂o" in body), "masa 18": "18" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="basic-pierwiastek-h2o", domain="wiedza", level=1, lang="pl", title="Wiedza: wzór chemiczny",
         prompt="Podaj wzór chemiczny wody i masę cząsteczkową (H=1, O=16). Format: `Wzór: X, Masa: Y u`.",
         max_tokens=150, evaluator=lambda t, _=(""): _h2o(t), expect="Wzór: H₂O, Masa: 18 u.")
]


def fill() -> None:
    register(_T)
