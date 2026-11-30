# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-kolejka-cykliczna
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1400,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=d4735e3a265e16ee
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""ds-kolejka-cykliczna — Pułapka: kolejka cykliczna

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="ds-kolejka-cykliczna", domain="struktury_danych", level=4, lang="pl", tags=["edge"],
         title="Pułapka: kolejka cykliczna",
         prompt=("Kolejka cykliczna w tablicy rozmiaru 5 ma head = 4 i tail = 1 (indeksy, bez licznika). "
                 "head wskazuje następny element do odczytu, tail następne wolne miejsce do zapisu. "
                 "Ile elementów zawiera, jeśli używamy jednego wolnego slotu? Format: `Elementów: <liczba>`."),
         max_tokens=350,
         evaluator=has_num(2, 1e-9, ["element", "slotu", "rozmiar"]),
         expect="Elementów: 2 — (1 − 4) mod 5 = 2.")
]


def fill() -> None:
    register(_T)
