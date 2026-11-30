# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-find
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""linux-find — Linux: find + exec

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-find", domain="linux", level=2, lang="pl", title="Linux: find + exec",
         prompt=("Napisz polecenie `find`, które znajdzie w `/var/log` wszystkie pliki `.log` starsze niż 7 dni "
                 "i każdy usunie. Musi być bezpieczne przy pustej liście i obsługiwać nazwy ze spacjami.\n"
                 "Zwróć polecenie w ```bash."),
         max_tokens=350,
         evaluator=kw([("-name", ["-name", "-iname"]), ("-mtime", ["-mtime"]),
                       ("-delete/-exec", ["-delete", "-exec rm", "-exec rm -f"]), ("typ pliku", ["-type f"])]),
         expect="find /var/log -type f -name '*.log' -mtime +7 -delete")
]


def fill() -> None:
    register(_T)
