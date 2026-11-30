# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-debug-strategia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""prog-debug-strategia — Strategia debugowania

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-debug-strategia", domain="programowanie", level=2, lang="pl",
        title="Strategia debugowania",
        prompt=(
            "Aplikacja produkcyjna zwraca błędne dane tylko u 1% użytkowników i tylko w piątki po 22:00. "
            "Podaj 4 konkretne kroki diagnozy w kolejności, każdy w osobnej linii."
        ),
        max_tokens=450,
        evaluator=any_group([["log"], ["metryk", "monitor", "repro"], ["dane", "warunk", "środowisk", "srodowisk"], ["izol", "hipotez", "bisekcj", "test"]]),
        expect=("1) Przejrzeć logi i metryki z okna 22:00. 2) Spróbować reprodukcji na danych z piątku. "
                "3) Wyizolować zmienną środowiskową. 4) Postawić hipotezę i zweryfikować testem."),
    )
]


def fill() -> None:
    register(_T)
