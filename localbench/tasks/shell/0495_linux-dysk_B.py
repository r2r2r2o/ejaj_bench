# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-dysk
# verifier_kind=rubric_judge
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""linux-dysk — Linux: zajętość dysku

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-dysk", domain="linux", level=1, lang="pl", title="Linux: zajętość dysku",
         prompt=("Dysk jest pełny, ale `du -sh *` nie pokazuje dużych plików. Podaj 3 rzeczy do sprawdzenia "
                 "(np. usunięte-ale-otwarte pliki, inny mount) — po jednym punkcie na linię, z poleceniem."),
         max_tokens=400,
         evaluator=kw([("usunięte otwarte", ["deleted", "usunięt", "usuniet", "lsof", "otwart"]),
                       ("mount/inne systemy", ["df -h", "mount", "inny system", "tmpfs", "overlay"]),
                       ("dziennik/inode", ["inode", "df -i", "journal", "journald", "log"])]),
         expect="(1) `lsof +L1` — pliki usunięte, ale trzymane przez proces; (2) `df -h` / `findmnt` — pełny "
                "może być inny montowany system; (3) `df -i` (wyczerpane inody) i `journalctl --disk-usage`.")
]


def fill() -> None:
    register(_T)
