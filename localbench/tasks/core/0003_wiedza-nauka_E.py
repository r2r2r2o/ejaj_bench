# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-nauka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""wiedza-nauka — Fakty naukowe (chemia + fizyka + biologia)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-nauka", domain="wiedza", level=2,
        title="Fakty naukowe (chemia + fizyka + biologia)",
        prompt=(
            "Odpowiedz na trzy pytania, każde w osobnej linii, bez wyjaśnień:\n"
            "1) Symbol chemiczny potasu?\n"
            "2) Jaka jednostka w układzie SI opisuje moc?\n"
            "3) Ile komór ma dorosły człowiek — odpowiedz rzędem wielkości (np. 'milion', 'bilion')?"
        ),
        max_tokens=200,
        evaluator=any_group([["k"], ["wat", "watt"], ["bilion", "trylion", "10^13", "10^14", "biliard"]]),
        expect="K / wat / bilion (rzędu 10^13)",
    )
]


def fill() -> None:
    register(_T)
