# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-macierz-jednostkowa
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
"""mat-macierz-jednostkowa — Macierze: macierz jednostkowa (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="mat-macierz-jednostkowa", domain="macierze", level=1, lang="pl",
         title="Macierze: macierz jednostkowa (banalne)",
         prompt=("Czym jest macierz jednostkowa I₃ i ile wynosi A·I₃ dla dowolnej macierzy A o wymiarze 3×3? "
                 "Format: `A·I₃ = <odpowiedź>`."),
         max_tokens=400,
         evaluator=kw([("jednostkowa", ["jedynk", "diagonal", "przekątn", "przekatn"]),
                       ("wynik", ["ta sama macierz", "nie zmienia", "bez zmian", "równa się a", "rowna sie a",
                                  "= a", "równa a", "rowna a", "a·i", "a*i", "a razy i"])]),
         expect="I₃ ma jedynki na przekątnej i zera poza nią; A·I₃ = A (macierz nie zmienia się).")
]


def fill() -> None:
    register(_T)
