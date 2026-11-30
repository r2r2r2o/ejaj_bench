# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-zegar
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""edge-zegar — Pułapka: kąt wskazówek

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _clock(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if _re.search(r"7[.,]5", body):
        return 1.0, "7,5°"
    if _re.search(r"\b7\b", body) and "stopn" in body.lower():
        return 0.7, "7 (zaokrąglone) — oczekiwano 7,5"
    return 0.0, f"oczekiwano 7,5°, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="edge-zegar", domain="logika", level=4, lang="pl", tags=["edge"],
         title="Pułapka: kąt wskazówek",
         prompt=("Jaki jest mniejszy kąt między wskazówkami zegara o 3:15? Podaj w stopniach. "
                 "Format: `Kąt: <liczba>°`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _clock(t),
         expect="Kąt: 7,5° — wskazówka godzinowa nie stoi na 3, o 3:15 jest na 3,25 h → 97,5°, minutowa 90°.")
]


def fill() -> None:
    register(_T)
