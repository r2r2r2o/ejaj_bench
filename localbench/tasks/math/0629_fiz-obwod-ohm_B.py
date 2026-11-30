# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-obwod-ohm
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""fiz-obwod-ohm — Fizyka: prawo Ohma

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _ohm(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    has_i = bool(_re.search(r"\bi\s*=\s*3\b|\b3\s*a\b|\b3\s*amper", body))
    has_p = bool(_re.search(r"\bp\s*=\s*36\b|\b36\s*w\b|\b36\s*wat", body))
    if has_i and has_p:
        return 1.0, "I=3 A, P=36 W"
    if has_i or has_p:
        return 0.4, f"częściowo: I={has_i}, P={has_p}"
    return 0.0, f"brak I=3 A i P=36 W: {body[:60]!r}"

_T: list[Task] = [
    Task(key="fiz-obwod-ohm", domain="fizyka", level=1, lang="pl", title="Fizyka: prawo Ohma",
         prompt=("Napięcie 12 V na oporniku 4 Ω. Podaj prąd i moc wydzielaną na oporniku. "
                 "Format: `I = <liczba> A, P = <liczba> W`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _ohm(t),
         expect="I = 3 A, P = 36 W (U²/R).")
]


def fill() -> None:
    register(_T)
