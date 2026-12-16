# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-real-merge-branch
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
"""git-real-merge-branch — Git: praca na branchu (realny test)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-real-merge-branch", domain="git", level=2, lang="pl", title="Git: praca na branchu (realny test)",
         prompt=("Napisz polecenia: utwórz branch `feature`, przełącz się na niego, dodaj plik `f.txt` z treścią "
                 "`x`, zacommituj jako `feat: f`, wróć na `main` i zmerguj `feature` (fast-forward też OK).\n"
                 "Zwróć polecenia w ```bash."),
         max_tokens=450,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'"],
                            ["git switch -c feature", "printf 'x\n' > f.txt", "git add f.txt",
                             "git commit -m 'feat: f'", "git switch main", "git merge feature"],
                            ['branch:main', 'mustcmd:git merge-base --is-ancestor refs/heads/feature main '
                             '&& git reflog show --format=%gs refs/heads/feature | grep -Fxq "commit: feat: f" '
                             '&& test "$(git show feature:f.txt)" = x '
                             '&& test "$(git show HEAD:f.txt)" = x '
                             '&& test "$(git log -1 --format=%s feature)" = "feat: f" '
                             '&& printf VERIFIED::VERIFIED', 'rc:0']),
             solution="git switch -c feature\necho x > f.txt\ngit add f.txt\n"
                      "git commit -m \"feat: f\"\ngit switch main\ngit merge feature",
         expect="git switch -c feature\nprintf 'x\\n' > f.txt\ngit add f.txt\ngit commit -m 'feat: f'\ngit switch main\ngit merge feature\nUwaga: scalenie feature do main; gałąź feature pozostaje.")
]


def fill() -> None:
    register(_T)
