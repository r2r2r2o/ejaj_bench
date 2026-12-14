# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pitagoras
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=2c624232cdd22177
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-pitagoras — Matematyka: twierdzenie Pitagorasa

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import keep_attributes, single_answer

_T: list[Task] = [
    Task(key="mat-pitagoras", domain="matematyka", level=1, lang="pl", title="Matematyka: twierdzenie Pitagorasa",
         prompt=("Prostokąt ma przekątną 10 i jeden bok 6. Ile wynosi drugi bok? Format: `Bok: <liczba>`."),
         max_tokens=250,
         # Jeden wynik przy `Bok:` (karta 142 core-v1); atrybuty dotychczasowego has_num zostają.
         evaluator=keep_attributes(single_answer(number_is(8), strict_label=True), has_num(8, 1e-6, ["bok", "pita"])),
         expect="Bok: 8 (6-8-10).")
]


def fill() -> None:
    register(_T)
