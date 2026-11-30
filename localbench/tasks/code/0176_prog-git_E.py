# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-git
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""prog-git — Git: praktyczne scenariusze

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-git", domain="programowanie", level=2, lang="pl",
        title="Git: praktyczne scenariusze",
        prompt=(
            "Odpowiedz krótko, komendami:\n"
            "1) Jak cofnąć OSTATNI commit, zachowując zmiany w plikach?\n"
            "2) Jak przenieść 3 ostatnie commity na inną gałąź?\n"
            "3) Jak sprawdzić, kto ostatnio zmienił konkretną linię pliku?"
        ),
        max_tokens=400,
        evaluator=any_group([["reset --soft", "reset soft"], ["cherry-pick", "rebase", "reset --hard", "branch"], ["blame"]]),
        expect="git reset --soft HEAD~1 / cherry-pick lub rebase / git blame",
    )
]


def fill() -> None:
    register(_T)
