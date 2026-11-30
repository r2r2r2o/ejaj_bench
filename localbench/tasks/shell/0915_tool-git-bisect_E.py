# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-git-bisect
# verifier_kind=consistency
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
"""tool-git-bisect — Narzędzia: git bisect

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-git-bisect", domain="narzedzia", level=2, lang="pl",
         title="Narzędzia: git bisect",
         prompt=("Jak znaleźć commit, który wprowadził błąd, mając dobry commit `v1.0` i zły `HEAD`? "
                 "Podaj sekwencję poleceń bisect. Format: blok ```bash."),
         max_tokens=1050,
         evaluator=kw([("start", ["bisect start"]), ("bad", ["bisect bad"]), ("good", ["bisect good"]),
                       ("reset", ["bisect reset"])]),
         expect="```bash\\ngit bisect start\\ngit bisect bad\\ngit bisect good v1.0\\n"
                "# testuj kolejne commity: git bisect good / git bisect bad\\ngit bisect reset\\n```")
]


def fill() -> None:
    register(_T)
