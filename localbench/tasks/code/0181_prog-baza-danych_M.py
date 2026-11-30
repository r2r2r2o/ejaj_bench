# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-baza-danych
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""prog-baza-danych — Bazy danych: N+1 i transakcje

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-baza-danych", domain="programowanie", level=3, lang="pl",
        title="Bazy danych: N+1 i transakcje",
        prompt=(
            "Wyjaśnij: (1) problem N+1 zapytań i jak go rozwiązać, (2) czym są poziomy izolacji transakcji "
            "i dlaczego READ COMMITTED wciąż dopuszcza anomalie. Maksymalnie 5 zdań."
        ),
        max_tokens=450,
        evaluator=any_group([["n+1", "n + 1"], ["join", "eager", "batch", "prefetch", "include"], ["izolacj"], ["niepowtarzaln", "phantom", "read committed", "anomali"]]),
        expect="N+1 → join/eager; izolacje; phantom/dirty read",
    )
]


def fill() -> None:
    register(_T)
