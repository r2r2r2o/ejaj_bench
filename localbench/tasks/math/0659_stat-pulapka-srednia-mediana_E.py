# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-pulapka-srednia-mediana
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
"""stat-pulapka-srednia-mediana — Edge case: średnia vs mediana

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _salary(text: str) -> tuple[float, str]:
    body = (text or "").replace(" ", "").replace("\u00a0", "")
    checks = {"średnia 7600": "7600" in body, "mediana 4000": "4000" in body,
              "wybór mediany": "mediana" in body.lower()}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="stat-pulapka-srednia-mediana", domain="statystyka", level=2, lang="pl", tags=["edge"],
         title="Edge case: średnia vs mediana",
         prompt=("W firmie 9 osób zarabia 4000 zł, a prezes 40 000 zł. Podaj średnią i medianę oraz wskaż, "
                 "która miara lepiej opisuje „typową” pensję. Format: `średnia: X, mediana: Y`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _salary(t),
         expect="średnia: 7600, mediana: 4000 — mediana lepiej opisuje typową pensję (średnią zawyża outlier).")
]


def fill() -> None:
    register(_T)
