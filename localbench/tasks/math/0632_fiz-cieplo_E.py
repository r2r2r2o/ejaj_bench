# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-cieplo
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=d6e5a20b30f87216
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-cieplo — Fizyka: ciepło właściwe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-cieplo", domain="fizyka", level=2, lang="pl", title="Fizyka: ciepło właściwe",
         prompt=("Ile energii trzeba, by ogrzać 2 kg wody o 30 K? Ciepło właściwe wody 4200 J/(kg·K). "
                 "Podaj w kJ. Format: `Q = <liczba> kJ`."),
         max_tokens=700,
         evaluator=has_num(252, 0.5, ["kj", "252", "q"]),
         expect="Q = 252 kJ (2·4200·30 = 252 000 J).")
]


def fill() -> None:
    register(_T)
