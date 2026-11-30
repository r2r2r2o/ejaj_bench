# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-systemd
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""linux-systemd — Linux: systemd unit

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-systemd", domain="linux", level=3, lang="pl", title="Linux: systemd unit",
         prompt=("Napisz unit `mojaaplikacja.service` uruchamiający `/opt/app/serwer --port 8080` jako użytkownika "
                 "`app`, z restartem przy błędzie i limitem pamięci 512M.\nZwróć plik w ```ini."),
         max_tokens=900,
         evaluator=kw([("[Unit]", ["[unit]"]), ("[Service]", ["[service]"]), ("ExecStart", ["execstart"]),
                       ("User=", ["user="]), ("Restart=", ["restart="]), ("MemoryMax", ["memorymax", "memorylimit"])]),
         expect="[Unit] Description=... / [Service] ExecStart=/opt/app/serwer --port 8080, User=app, Restart=on-failure, "
                "MemoryMax=512M / [Install] WantedBy=multi-user.target")
]


def fill() -> None:
    register(_T)
