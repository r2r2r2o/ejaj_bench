# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-lotto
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
"""mat-lotto — Matematyka: kombinatoryka (lotto)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _lotto(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(" ", "").replace("\u00a0", "").replace(",", "")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    ok = "13983816" in body or "13.983.816" in body or "13983816" in body
    return (1.0 if ok else 0.0), ("13 983 816" if ok else f"oczekiwano 13 983 816, jest {body[:60]!r}")

_T: list[Task] = [
    Task(key="mat-lotto", domain="matematyka", level=3, lang="pl", title="Matematyka: kombinatoryka (lotto)",
         prompt=("Ile jest możliwych wyników 6 liczb z 49 (kolejność nieważna)? Podaj liczbę. "
                 "Format: `Wyników: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _lotto(t),
         expect="13 983 816 = C(49,6) = 49!/(6!·43!).")
]


def fill() -> None:
    register(_T)
