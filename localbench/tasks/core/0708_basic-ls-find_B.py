# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-ls-find
# verifier_kind=consistency
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-ls-find — Linux: podstawowe polecenia

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-ls-find", domain="linux", level=1, lang="pl", title="Linux: podstawowe polecenia",
         prompt=("Podaj polecenie: (1) wyświetl zawartość katalogu z rozmiarami, (2) zmień katalog na wyżej, "
                 "(3) wyświetl zawartość pliku `log.txt` w całości. Trzy linie w ```bash."),
         max_tokens=200, evaluator=kw([("ls -la", ["ls -la", "ls -l", "ll"]), ("cd ..", ["cd .."]),
                                        ("cat", ["cat", "less", "more"])]),
         expect="ls -la\ncd ..\ncat log.txt")
]


def fill() -> None:
    register(_T)
