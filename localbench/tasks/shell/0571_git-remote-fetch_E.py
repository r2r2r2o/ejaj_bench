# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-remote-fetch
# verifier_kind=rubric_judge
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
"""git-remote-fetch — Git: praca z remote

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-remote-fetch", domain="git", level=2, lang="pl", title="Git: praca z remote",
         prompt=("Czym różni się `git fetch` od `git pull`? Jak sprawdzić, co jest w origin/main, czego nie ma "
                 "lokalnie? Podaj dwa polecenia w ```bash i jedno zdanie wyjaśnienia."),
         max_tokens=800,
         evaluator=kw([("fetch", ["git fetch"]), ("pull", ["pull", "fetch + merge", "fetch i merge", "rebase"]),
                       ("porównanie", ["git log", "origin/main", "..head", "diff"])]),
         expect="`git fetch` pobiera obiekty i aktualizuje origin/main, nie zmieniając HEAD; `git pull` = fetch + merge "
                "(lub rebase). Podgląd: `git fetch && git log --oneline HEAD..origin/main` (albo `git diff HEAD origin/main`).")
]


def fill() -> None:
    register(_T)
