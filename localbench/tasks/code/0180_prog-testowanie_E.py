# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-testowanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""prog-testowanie — Testowanie i piramida testów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-testowanie", domain="programowanie", level=2, lang="pl",
        title="Testowanie i piramida testów",
        prompt=(
            "Czym różni się test jednostkowy od integracyjnego? Podaj po jednym przykładzie dla każdego "
            "i wyjaśnij, dlaczego nie należy testować jednostkowo warstwy HTTP. Maksymalnie 5 zdań."
        ),
        max_tokens=400,
        evaluator=any_group([["jedn"], ["integra"], ["http", "sieci", "powol", "kruche", "mock"]]),
        expect=("Test jednostkowy sprawdza jedną funkcję w izolacji, np. walidację emaila. Test integracyjny "
                "sprawdza współdziałanie, np. zapis do bazy. Warstwy HTTP nie testujemy jednostkowo, bo jest wolna, "
                "krucha i zależna od sieci."),
    )
]


def fill() -> None:
    register(_T)
