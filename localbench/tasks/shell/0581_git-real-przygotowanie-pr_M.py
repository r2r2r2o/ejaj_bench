# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-real-przygotowanie-pr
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
"""git-real-przygotowanie-pr — Git: przygotowanie brancha do PR (realny test)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

SETUP_BASIC = [
    "git init -q -b main",
    "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
    "printf 'b\n' > b.txt && git add . && git commit -qm 'drugi'",
    "printf 'c\n' > c.txt && git add . && git commit -qm 'trzeci'",
]

_T: list[Task] = [
    Task(key="git-real-przygotowanie-pr", domain="git", level=3, lang="pl",
         title="Git: przygotowanie brancha do PR (realny test)",
         prompt=("Masz 3 commity na `main`. Chcesz utworzyć branch `feat/raport`, dodać do niego dwa commity "
                 "(`feat: raport`, `test: raport`) ze zmianami w `r.txt` i `t.txt`, i pozostawić `main` bez zmian.\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=500,
         evaluator=git_eval(SETUP_BASIC + ["git rev-parse main > .git/lb-main-original"],
                            ["git switch -c feat/raport", "printf 'r\n' > r.txt", "git add r.txt",
                             "git commit -m 'feat: raport'", "printf 't\n' > t.txt", "git add t.txt",
                             "git commit -m 'test: raport'"],
                            ["branch:feat/raport", "file:r.txt", "file:t.txt", "commit:test: raport",
                             "cmd:git log --oneline main | wc -l::3", 'mustcmd:test "$(git rev-parse main)" = "$(cat .git/lb-main-original)" && test "$(git rev-list --count main..HEAD)" = 2 && test "$(git log -1 --format=%s HEAD^)" = "feat: raport" && test "$(git log -1 --format=%s HEAD)" = "test: raport" && git cat-file -e HEAD^:r.txt && git cat-file -e HEAD:t.txt && git diff --name-only HEAD^^ HEAD^ | grep -Fxq r.txt && git diff --name-only HEAD^ HEAD | grep -Fxq t.txt && printf VERIFIED::VERIFIED', 'rc:0']),
             solution="git switch -c feat/raport\necho r > r.txt\ngit add r.txt\ngit commit -m 'feat: raport'\n"
                      "echo t > t.txt\ngit add t.txt\ngit commit -m 'test: raport'",
         expect="git switch -c feat/raport\nprintf 'r\\n' > r.txt\ngit add r.txt\ngit commit -m 'feat: raport'\nprintf 't\\n' > t.txt\ngit add t.txt\ngit commit -m 'test: raport'\nUwaga: dwa commity na feat/raport; main nietknięty (git log --oneline main nadal pokazuje 3 commity).")
]


def fill() -> None:
    register(_T)
