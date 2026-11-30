# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-grep-rygory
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""linux-grep-rygory — Linux: grep — regexy i kontekst

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-grep-rygory", domain="linux", level=2, lang="pl", title="Linux: grep — regexy i kontekst",
         prompt=("Napisz polecenie `grep`, które w `app.log` pokaże wszystkie linie z `ERROR` (nie `error` "
                 "wielkimi literami? uwaga: dokładnie słowo ERROR) wraz z 2 liniami kontekstu przed i po, "
                 "bez numerów linii. Podaj polecenie w ```bash."),
         max_tokens=500,
         evaluator=kw([("grep", ["grep"]), ("kontekst", ["-c 2", "-c2", "-b 2", "-a 2", "-c 2"]),
                       ("całe słowo", ["-w", "-w", "\\berror\\b", "\\bERROR\\b"])]),
         expect="grep -C 2 -w ERROR app.log")
]


def fill() -> None:
    register(_T)
