# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-git-status
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-git-status — Git: status (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-git-status", domain="git", level=1, lang="pl", title="Git: status (banalne)",
         prompt="Czym różni się `git status` od `git log --oneline`? Jedno zdanie dla każdego.",
         max_tokens=200, evaluator=kw([("status", ["stan", "zmian", "robocz", "niezacommit", "staged"]),
                                        ("log", ["histori", "commit", "commity"])]),
         expect="`git status` pokazuje stan katalogu roboczego i indeksu (co zmienione/niezacommitowane); "
                "`git log --oneline` to historia commitów w skróconej formie.")
]


def fill() -> None:
    register(_T)
