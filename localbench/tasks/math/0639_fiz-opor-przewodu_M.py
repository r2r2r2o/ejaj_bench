# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-opor-przewodu
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""fiz-opor-przewodu — Fizyka: opór przewodu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _resistance(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    ok = bool(_re.search(r"0\.85|0,85", body)) or bool(_re.search(r"\b85\b", body))
    return (1.0 if ok else 0.0), ("0,85 Ω" if ok else f"oczekiwano 0,85 Ω, jest {body[:60]!r}")

_T: list[Task] = [
    Task(key="fiz-opor-przewodu", domain="fizyka", level=3, lang="pl", title="Fizyka: opór przewodu",
         prompt=("Przewód miedziany o długości 100 m i przekroju 2 mm². Rezystywność miedzi 0,017 Ω·mm²/m. "
                 "Ile wynosi opór? Format: `R = <liczba> Ω`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _resistance(t),
         expect="R = 0,85 Ω (ρl/S = 0,017·100/2).")
]


def fill() -> None:
    register(_T)
