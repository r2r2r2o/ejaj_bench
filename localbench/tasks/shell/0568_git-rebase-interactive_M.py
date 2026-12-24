# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-rebase-interactive
# verifier_kind=consistency
# execution_requirement=always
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""git-rebase-interactive — Git: squash dwóch commitów

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

SETUP_BASIC = [
    "git init -q -b main",
    "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
    "printf 'b\n' > b.txt && git add . && git commit -qm 'feat: a'",
    "printf 'c\n' > c.txt && git add . && git commit -qm 'feat: b'",
]

_T: list[Task] = [
    Task(key="git-rebase-interactive", domain="git", level=3, lang="pl", title="Git: squash dwóch commitów",
         prompt=("Masz 3 commity: `init`, `feat: a`, `feat: b`. Chcesz połączyć dwa ostatnie w jeden o treści "
                 "`feat: a+b`. Podaj polecenie rebase (bez interaktywnego edytora — użyj `GIT_SEQUENCE_EDITOR`) "
                 "lub inne podejście z `reset`.\nZwróć polecenia w ```bash."),
         max_tokens=600,
         evaluator=git_eval(SETUP_BASIC,
                            ["git reset --soft HEAD~2 && git commit -m 'feat: a+b'"],
                            ["commit:feat: a+b", "cmd:git log --oneline | wc -l::2", 'mustcmd:test "$(git show HEAD:b.txt)" = b && test "$(git show HEAD:c.txt)" = c && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git reset --soft HEAD~2\ngit commit -m \"feat: a+b\"",
         expect="git reset --soft HEAD~2 && git commit -m 'feat: a+b'\nAlternatywa: rebase -i z fixup i GIT_SEQUENCE_EDITOR.\nUwaga: łączy dwa ostatnie commity w jeden (feat: a+b), zachowując ich zawartość.")
]


def fill() -> None:
    register(_T)
