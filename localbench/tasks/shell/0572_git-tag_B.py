# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-tag
# verifier_kind=consistency
# execution_requirement=none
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
"""git-tag — Git: tagowanie wydania

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import git_required_actions, kw

_T: list[Task] = [
    Task(key="git-tag", domain="git", level=1, lang="pl", title="Git: tagowanie wydania",
         prompt=("Utwórz tag adnotowany `v1.0.0` z opisem `Release 1.0.0` i wypchnij go do origin. Podaj oba "
                 "polecenia w ```bash i wyjaśnij różnicę między tagiem lekkim a adnotowanym (1 zdanie)."),
         max_tokens=400,
         evaluator=git_required_actions(kw([("tag -a", ["tag -a", "tag  -a", "-a v1.0.0", "git tag -a"]), ("message", ["-m"]),
                       ("push tag", ["push origin", "push --tags"])]), "tag"),
         expect="git tag -a v1.0.0 -m 'Release 1.0.0'; git push origin v1.0.0. Tag adnotowany ma autora, datę i "
                "wiadomość (obiekt), lekki to tylko wskaźnik na commit.")
]


def fill() -> None:
    register(_T)
