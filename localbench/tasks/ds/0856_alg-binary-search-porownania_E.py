# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-binary-search-porownania
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=4a44dc15364204a8
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""alg-binary-search-porownania — Algorytmy: ile porównań w wyszukiwaniu binarnym

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="alg-binary-search-porownania", domain="algorytmy", level=2, lang="pl",
         title="Algorytmy: ile porównań w wyszukiwaniu binarnym",
         prompt=("Ile maksymalnie porównań wykona wyszukiwanie binarne w posortowanej tablicy 1000 elementów? "
                 "Format: `Porównania: <liczba>`."),
         max_tokens=250,
         evaluator=has_num(10, 1e-9, ["log", "porówna", "porowna"]),
         expect="Porównania: 10 — log₂(1000) ≈ 9,97, więc trzeba 10 kroków.")
]


def fill() -> None:
    register(_T)
