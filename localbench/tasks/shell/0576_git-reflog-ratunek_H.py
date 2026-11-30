# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-reflog-ratunek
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
"""git-reflog-ratunek — Edge case: odzyskanie po reset --hard

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="git-reflog-ratunek", domain="git", level=4, lang="pl", tags=["edge"],
         title="Edge case: odzyskanie po reset --hard",
         prompt=("Zrobiłeś `git reset --hard HEAD~3` i zniknęły 3 commity. Jak je odzyskać? Podaj polecenia "
                 "(reflog + branch/reset) w ```bash i wyjaśnij, dlaczego dane nadal istnieją."),
         max_tokens=600,
         evaluator=kw([("reflog", ["reflog"]), ("reset/branch", ["reset --hard", "branch", "checkout"]),
                       ("dlaczego", ["obiekt", "niedostęp", "niedostep", "garbage", "gc", "wskaźnik", "wskaznik"])]),
         expect="git reflog → znajdź hash sprzed resetu → git reset --hard <hash> (albo git branch odzyskany <hash>). "
                "Commity nadal istnieją jako obiekty w bazie; reset tylko przesunął wskaźnik, a gc usuwa je później.")
]


def fill() -> None:
    register(_T)
