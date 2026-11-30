# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-pulapka-force-push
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""git-pulapka-force-push — Pułapka: force push na main

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-pulapka-force-push", domain="git", level=4, lang="pl", tags=["edge"],
         title="Pułapka: force push na main",
         prompt=("Kolega zrobił `git push --force` na `main` i zniknęły commity innych. Jak je odzyskać i jak "
                 "zapobiec temu w przyszłości? Podaj po jednym konkretnym rozwiązaniu na oba punkty."),
         max_tokens=800,
         evaluator=kw([("reflog/origin", ["reflog", "origin/main", "odzysk", "hash"]),
                       ("ochrona brancha", ["protected", "ochrona", "allow force", "force push off", "ruleset", "branch protection"])]),
         expect="Odzyskanie: na klonie, który ma stare commity — `git reflog`/`git log origin/main` i push z "
                "poprawnym hashem (`git push --force-with-lease origin <hash>:main`). Profilaktyka: włącz branch "
                "protection / ruleset blokujący force push do main.")
]


def fill() -> None:
    register(_T)
