# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-real-tag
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""git-real-tag — Git: tag wydania (realny test)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_eval

_T: list[Task] = [
    Task(key="git-real-tag", domain="git", level=2, lang="pl", title="Git: tag wydania (realny test)",
         prompt=("W repozytorium z jednym commitem utwórz tag adnotowany `v2.0.0` z opisem `Wydanie 2.0`.\n"
                 "Zwróć polecenie w ```bash."),
         max_tokens=400,
         evaluator=git_eval(["git init -q -b main", "printf 'a\n' > a.txt && git add . && git commit -qm 'init'"],
                            ["git tag -a v2.0.0 -m 'Wydanie 2.0'"],
                            ["cmd:git tag -l::v2.0.0", "cmd:git cat-file -t v2.0.0::tag", 'mustcmd:test "$(git for-each-ref --format=\'%(contents:subject)\' refs/tags/v2.0.0)" = "Wydanie 2.0" && printf VERIFIED::VERIFIED', 'rc:0']),
         solution="git tag -a v2.0.0 -m \"Wydanie 2.0\"",
         expect="git tag -a v2.0.0 -m 'Wydanie 2.0'")
]


def fill() -> None:
    register(_T)
