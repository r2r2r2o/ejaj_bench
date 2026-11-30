# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-systemd-unit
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
"""tool-systemd-unit — Narzędzia: systemd — unit usługi

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-systemd-unit", domain="narzedzia", level=3, lang="pl",
         title="Narzędzia: systemd — unit usługi",
         prompt=("Napisz minimalny unit systemd dla usługi `/usr/local/bin/api`, uruchamianej po sieci, "
                 "z automatycznym restartem po błędzie i włączanej przy starcie systemu. "
                 "Zwróć kod w ```ini."),
         max_tokens=600,
         evaluator=kw([("sekcje", ["[unit]", "[service]", "[install]"]),
                       ("sieć", ["after=network", "after=network-online", "wants=network"]),
                       ("restart", ["restart=on-failure"]),
                       ("install", ["wantedby=multi-user.target"])]),
         expect="```ini\n[Unit]\nDescription=API\nAfter=network-online.target\nWants=network-online.target\n\n"
                "[Service]\nExecStart=/usr/local/bin/api\nRestart=on-failure\n\n"
                "[Install]\nWantedBy=multi-user.target\n```")
]


def fill() -> None:
    register(_T)
