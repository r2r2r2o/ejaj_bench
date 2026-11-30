# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-det-macierz
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""u-top-det-macierz — Macierze: wyznacznik i odwrotność 3×3

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="u-top-det-macierz", domain="macierze", level=6,
             title="Macierze: wyznacznik i odwrotność 3×3",
             prompt=(
                 "Dana jest macierz A = [[2, 1, 1], [1, 3, 2], [1, 0, 0]]. "
                 "Podaj jej wyznacznik ORAZ pierwszy wiersz macierzy odwrotnej A⁻¹, "
                 "w formacie:\n`det: <liczba>`\n`wiersz1: <a> <b> <c>`"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["det: -1"],
                 ["wiersz1: 0 0 1"],
             ]),
             expect="det: -1\nwiersz1: 0 0 1\nSprawdzenie: A⁻¹ = [[0,0,1],[-2,1,3],[3,-1,-5]]; iloczyn A·A⁻¹ = I.",
             solution="det: -1\nwiersz1: 0 0 1")
]


def fill() -> None:
    register(_T)
