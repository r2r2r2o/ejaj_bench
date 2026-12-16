# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-commit-amend
# verifier_kind=consistency
# execution_requirement=always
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""git-commit-amend — Git: poprawka ostatniego commita

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-commit-amend", domain="git", level=2, lang="pl", title="Git: poprawka ostatniego commita",
         prompt=("Ostatni commit ma zły komunikat `init2` i brakuje w nim pliku `b.txt` (istnieje w katalogu, "
                 "nie jest w indeksie). Napisz polecenia, które dodadzą plik do ostatniego commita i zmienią "
                 "jego treść na `feat: dodaj b`, bez tworzenia nowego commita.\nZwróć polecenia w ```bash."),
         max_tokens=400,
         evaluator=git_eval([
                                "git init -q -b main",
                                "printf 'a\n' > a.txt && git add . && git commit -qm 'init'",
                                "printf 'x\n' > x.txt && git add x.txt && git commit -qm 'init2'",
                                "printf 'b\n' > b.txt",
                            ],
                            ["git add b.txt && git commit --amend -m 'feat: dodaj b'"],
                            ['mustcmd:test "$(git log -1 --format=%s)" = "feat: dodaj b" '
                             '&& test "$(git rev-list --count HEAD)" = 2 '
                             '&& test "$(git show HEAD:b.txt)" = b '
                             '&& test "$(git show HEAD:x.txt)" = x '
                             "&& test \"$(git diff-tree --no-commit-id --name-only -r HEAD)\" = $'b.txt\\nx.txt' "
                             '&& printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git add b.txt\ngit commit --amend -m \"feat: dodaj b\"",
         expect="git add b.txt && git commit --amend -m 'feat: dodaj b'\nUwaga: poprawia ostatni commit (dołącza b.txt), więc łączna liczba commitów to 2, nie 3.")
]


def fill() -> None:
    register(_T)
