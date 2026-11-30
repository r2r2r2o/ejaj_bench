# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-edge-pusty-glob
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
"""linux-edge-pusty-glob — Edge case: pusty glob w bashu

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-edge-pusty-glob", domain="linux", level=4, lang="pl", tags=["edge"],
         title="Edge case: pusty glob w bashu",
         prompt=("Masz skrypt `for f in *.csv; do process \"$f\"; done`. Co się stanie, gdy w katalogu nie ma "
                 "żadnego CSV? Jak to naprawić w bashu (2 sposoby, w tym `-e` i `nullglob`)?"),
         max_tokens=1000,
         evaluator=kw([("literal", ["*.csv", "dosłown", "doslown", "niezmienion", "literaln"]),
                       ("shopt/nullglob", ["nullglob", "shopt"]),
                       ("test -e/continue", ["[ -e", "-f", "test", "continue", "istnieje"])]),
         expect="Bez dopasowań bash zostawia literalne `*.csv`, więc `process \"*.csv\"` dostanie nazwę ze "
                "gwiazdką. Naprawa: `shopt -s nullglob` albo `[ -e \"$f\" ] || continue` w pętli.")
]


def fill() -> None:
    register(_T)
