# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-analiza-obrotu
# verifier_kind=rubric_judge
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
"""logo-analiza-obrotu — Logo: ile obrotów i kątów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _turn_analysis(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    found = numbers(text or "")
    reps = any(abs(v - 12) < 1e-9 for v in found)
    angle = any(abs(v - 360) < 1e-9 for v in found)
    score = 0.5 * reps + 0.5 * angle
    return round(score, 2), f"powtórzenia=12 {'ok' if reps else 'NIE'} | kąt=360 {'ok' if angle else 'NIE'}"

_T: list[Task] = [
    Task(key="logo-analiza-obrotu", domain="logo", level=2, lang="pl",
         title="Logo: ile obrotów i kątów",
         prompt=("Ile razy wykona się ciało pętli `repeat 12 [ fd 10 rt 30 ]` i o jaki kąt łącznie obróci "
                 "się żółw? Format: `Powtórzenia: X, Kąt: Y°`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _turn_analysis(t),
         expect="Powtórzenia: 12, Kąt: 360° (12 · 30).")
]


def fill() -> None:
    register(_T)
