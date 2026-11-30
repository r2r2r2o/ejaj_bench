# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-worktree
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""git-worktree — Git: worktree i submoduły

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-worktree", domain="git", level=3, lang="pl", title="Git: worktree i submoduły",
         prompt=("Jak pracować równolegle na dwóch branchach bez klonowania repozytorium? Podaj polecenie `git worktree` "
                 "oraz jedno ograniczenie (czego nie można zrobić na tym samym branchu)."),
         max_tokens=550,
         evaluator=kw([("worktree add", ["git worktree add"]), ("branch", ["branch", "-b", "gałą", "gałę", "gala", "gale"]),
                       ("ograniczenie", ["ten sam branch", "tego samego branchu", "tej samej gałęzi", "tej samej galezi",
                                        "jednocześ", "jednoczes", "zajęt", "zajet", "jeden branch"])]),
         expect="git worktree add ../hotfix hotfix — osobny katalog roboczy dla brancha. Ograniczenie: nie można "
                "mieć tego samego brancha check-outowanego w dwóch worktree jednocześnie.")
]


def fill() -> None:
    register(_T)
