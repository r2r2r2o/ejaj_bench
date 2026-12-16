# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-cherry-pick
# verifier_kind=consistency
# execution_requirement=always
# capability_group=infra_chmura_devops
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
"""git-cherry-pick — Git: przeniesienie commita

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-cherry-pick", domain="git", level=3, lang="pl", title="Git: przeniesienie commita",
         prompt=("Na branchu `feature` jest commit `fix: literówka` (hash widoczny w `git log`). Chcesz przenieść "
                 "tylko ten commit na `main`. Napisz polecenia (uwzględnij przełączenie branchy).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
                             "git checkout -q -b feature", "printf 'f\n' > f.txt && git add . && git commit -qm 'feat: nowe'",
                             "printf 'fix\n' > fix.txt && git add . && git commit -qm 'fix: literówka'",
                             "git checkout -q main && git checkout -q feature"],
                            ["git cherry-pick feature"],
                            ["branch:main", "file:fix.txt", "commit:fix: literówka", 'mustcmd:test "$(git rev-list --count HEAD)" = 2 && test "$(git log -1 --format=%s)" = "fix: literówka" && test "$(git show HEAD:fix.txt)" = fix && test "$(git diff --name-only HEAD^ HEAD)" = fix.txt && ! git cat-file -e HEAD:f.txt 2>/dev/null && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git checkout main\ngit cherry-pick feature",
         expect="git checkout main\ngit cherry-pick feature\nUwaga: przenosi tylko wskazany commit (fix: literówka) na main, zachowując istniejącą historię.")
]


def fill() -> None:
    register(_T)
