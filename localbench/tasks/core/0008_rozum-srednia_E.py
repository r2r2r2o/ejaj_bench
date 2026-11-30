# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-srednia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""rozum-srednia — Średnia ważona

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(
        key="rozum-srednia", domain="rozumowanie", level=2,
        title="Średnia ważona",
        prompt=(
            "Student ma oceny: 4 (waga 1), 5 (waga 2), 3 (waga 3). Jaka jest średnia ważona?\n"
            "Podaj wynik z dokładnością do dwóch miejsc po przecinku, w formacie `Wynik: X.XX`."
        ),
        max_tokens=350,
        evaluator=number_is(3.83, tol=0.02),
        expect="Wynik: 3.83",
    )
]


def fill() -> None:
    register(_T)
