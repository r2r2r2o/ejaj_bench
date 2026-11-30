# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-umask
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""tool-umask — Pułapka: umask a uprawnienia nowych plików

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import nums_all

_T: list[Task] = [
    Task(key="tool-umask", domain="narzedzia", level=4, lang="pl", tags=["edge"],
         title="Pułapka: umask a uprawnienia nowych plików",
         prompt=("Przy `umask 022` jakie uprawnienia (ósemkowo) dostanie nowy plik utworzony przez program "
                 "z domyślnym 666, a jaki nowy katalog (777)? Format: `plik: X, katalog: Y`."),
         max_tokens=350,
         evaluator=nums_all([644, 755], labels=[["plik", "katalog"]]),
         expect="plik: 644, katalog: 755 (666 & ~022 = 644; 777 & ~022 = 755).")
]


def fill() -> None:
    register(_T)
