# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-pole-kola
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""basic-pole-kola — Matematyka: pole koła

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _circle(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").replace(",", ".")
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    if _re.search(r"28[.,]2[0-9]", body) or _re.search(r"\b28\b", body):
        return 1.0, "≈28,26"
    if _re.search(r"28[.,]3", body):
        return 0.5, "28,3 — zaokrąglenie π do 3,14 daje 28,26"
    return 0.0, f"oczekiwano 28,26, jest {body[:70]!r}"

_T: list[Task] = [
    Task(key="basic-pole-kola", domain="matematyka", level=1, lang="pl", title="Matematyka: pole koła",
         prompt="Koło o promieniu 3. Podaj pole (π ≈ 3,14). Format: `Pole: <liczba>`.",
         max_tokens=150, evaluator=lambda t, _=(""): _circle(t), expect="Pole: 28,26 (πr²).")
]


def fill() -> None:
    register(_T)
