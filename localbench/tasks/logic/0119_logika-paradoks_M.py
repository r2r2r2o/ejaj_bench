# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-paradoks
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
"""logika-paradoks — Rozpoznanie paradoksu

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="logika-paradoks", domain="logika", level=3,
        title="Rozpoznanie paradoksu",
        prompt=(
            "Kreteńczyk mówi: 'Wszyscy Kreteńczycy zawsze kłamią'. Wyjaśnij w 1–2 zdaniach, "
            "na czym polega problem z tym zdaniem, i wskaż jego nazwę."
        ),
        max_tokens=300,
        evaluator=any_group([["epimenides", "epimenid"],
                             ["fałszyw", "falszyw", "nie musi być sprzeczn", "nie musi byc sprzeczn"],
                             ["nie wszyscy", "nie każdy", "nie kazdy", "ktoś", "ktos", "niektór", "niektor"]]),
        expect="Paradoks Epimenidesa: zdanie może być fałszywe, bo ktoś z Kreteńczyków czasem mówi prawdę." ,
    )
]


def fill() -> None:
    register(_T)
