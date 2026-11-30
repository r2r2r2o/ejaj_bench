# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-stash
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
"""git-stash — Git: stash

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_required_actions, kw

_T: list[Task] = [
    Task(key="git-stash", domain="git", level=2, lang="pl", title="Git: stash",
         prompt=("Masz niezacommitowane zmiany, ale musisz szybko przełączyć branch. Napisz polecenia: schowanie "
                 "zmian, przełączenie na `hotfix`, powrót i przywrócenie zmian (łącznie z nieśledzonymi plikami).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=800,
         evaluator=git_required_actions(kw([("stash -u", ["stash", "-u", "--include-untracked", "untracked"]),
                       ("checkout", ["checkout", "switch"]), ("pop/apply", ["pop", "apply"])]), "stash"),
         expect="git stash push -u -m 'wip'; git switch hotfix; ...; git switch -; git stash pop")
]


def fill() -> None:
    register(_T)
