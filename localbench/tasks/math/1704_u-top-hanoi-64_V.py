# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-hanoi-64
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""u-top-hanoi-64 — Algorytmika: wieża Hanoi z 64 krążkami

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-hanoi-64", domain="algorytmika", level=5,
             title="Algorytmika: wieża Hanoi z 64 krążkami",
             prompt=(
                 "Ile ruchów potrzeba, aby przenieść wieżę Hanoi z 64 krążkami? Podaj DOKŁADNĄ "
                 "liczbę całkowitą (bez notacji naukowej i bez zaokrąglania). "
                 "Format: `Ruchów: <liczba>`"
             ),
             max_tokens=700,
             evaluator=number_is(18446744073709551615),
             expect="18446744073709551615 = 2^64 − 1. Zadanie sprawdza, czy model liczy na "
                    "dużych liczbach całkowitych (Python: 2**64 - 1), a nie w float — float "
                    "zgubiłby końcówkę (...551616).",
             solution="Ruchów: 18446744073709551615")
]


def fill() -> None:
    register(_T)
