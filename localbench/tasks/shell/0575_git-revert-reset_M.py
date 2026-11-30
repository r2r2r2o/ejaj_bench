# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-revert-reset
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""git-revert-reset — Git: cofanie zmian

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-revert-reset", domain="git", level=3, lang="pl", title="Git: cofanie zmian",
         prompt=("Czym różni się `git revert <hash>` od `git reset --hard <hash>`? Który jest bezpieczny na "
                 "wspólnym branchu i dlaczego? Maksymalnie 3 zdania."),
         max_tokens=400,
         evaluator=kw([("revert nowy commit", ["nowy commit", "odwrotn", "odwraca", "cofa efekt", "nowego commita"]),
                       ("reset przepisuje", ["przepisuj", "usuwa historię", "usuwa historie", "przesuwa", "przestawia"]),
                       ("bezpieczeństwo", ["wspóln", "wspoln", "remote", "push -f", "force", "bezpieczn"])]),
         expect="`revert` tworzy nowy commit odwracający zmiany (historia zostaje, bezpieczny na współdzielonym "
                "branchu). `reset --hard` przesuwa wskaźnik i kasuje zmiany z historii/roboczej — wymaga push -f "
                "i psuje pracę innych.")
]


def fill() -> None:
    register(_T)
