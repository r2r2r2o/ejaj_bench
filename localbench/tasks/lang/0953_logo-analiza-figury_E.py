# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-analiza-figury
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""logo-analiza-figury — Logo: co narysuje program (analiza)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _hexagon_analysis(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    name_ok = ("sześciokąt" in low or "szesciokat" in low or "heksagon" in low) and (
        "foremn" in low or "regularn" in low or "równo" in low or "rowno" in low)
    per_ok = any(abs(v - 300) < 1e-9 for v in numbers(text))
    score = 0.5 * name_ok + 0.5 * per_ok
    return round(score, 2), f"figura={'ok' if name_ok else 'NIE'} | obwód=300 {'ok' if per_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="logo-analiza-figury", domain="logo", level=2, lang="pl",
         title="Logo: co narysuje program (analiza)",
         prompt=("Co narysuje program `repeat 6 [ fd 50 rt 60 ]`? Podaj nazwę figury i obwód. "
                 "Format: `Figura: <nazwa>, Obwód: <liczba>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _hexagon_analysis(t),
         expect="Figura: sześciokąt foremny, Obwód: 300 (6 · 50).")
]


def fill() -> None:
    register(_T)
