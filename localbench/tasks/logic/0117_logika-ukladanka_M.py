# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-ukladanka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""logika-ukladanka — Zagadka z przypisaniem

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="logika-ukladanka", domain="logika", level=3,
        title="Zagadka z przypisaniem",
        prompt=(
            "Trzy osoby (Ania, Bartek, Celina) mieszkają w trzech miastach: Warszawa, Kraków, Gdańsk — każda w innym.\n"
            "Ania nie mieszka w Warszawie. Bartek mieszka w Gdańsku. Gdzie mieszka Celina?\n"
            "Format: `Celina: <miasto>`."
        ),
        max_tokens=300,
        evaluator=matches(r"celina:\s*warszaw"),
        expect="Celina: Warszawa",
    )
]


def fill() -> None:
    register(_T)
