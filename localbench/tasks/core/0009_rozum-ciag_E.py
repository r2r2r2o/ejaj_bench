# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-ciag
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""rozum-ciag — Wykrycie reguły ciągu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="rozum-ciag", domain="rozumowanie", level=2,
        title="Wykrycie reguły ciągu",
        prompt=(
            "Ciąg: 2, 6, 12, 20, 30, ?. Jaka jest następna liczba i na jakiej zasadzie?\n"
            "Format: `Następna: <liczba>` w pierwszej linii, uzasadnienie w drugiej."
        ),
        max_tokens=250,
        # prompt wymaga uzasadnienia w drugiej linii — gołe „42” nie jest odpowiedzią
        evaluator=number_is(42, min_uzasadnienie=4),
        expect="Następna: 42.\nKażdy wyraz to n·(n+1) — kolejne różnice między wyrazami rosną o 2 (6−2=4, 12−6=6, 20−12=8, 30−20=10).",
    )
]


def fill() -> None:
    register(_T)
