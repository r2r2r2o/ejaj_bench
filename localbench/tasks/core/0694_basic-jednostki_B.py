# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-jednostki
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-jednostki — Wiedza: przeliczniki podstawowe

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _units(text: str) -> tuple[float, str]:
    body = (text or "")
    checks = {"1000": "1000" in body or "1 000" in body, "3600": "3600" in body or "3 600" in body,
              "bajty": "1024" in body or "1000" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="basic-jednostki", domain="wiedza", level=1, lang="pl", title="Wiedza: przeliczniki podstawowe",
         prompt=("Podaj: ile metrów ma kilometr, ile sekund ma godzina, ile bajtów ma kilobajt (KB). "
                 "Format: `1) X, 2) Y, 3) Z`."),
         max_tokens=200, evaluator=lambda t, _=(""): _units(t), expect="1) 1000, 2) 3600, 3) 1000 (lub 1024 w KiB).")
]


def fill() -> None:
    register(_T)
