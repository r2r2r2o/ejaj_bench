# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=tool-ssh-klucze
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
"""tool-ssh-klucze — Narzędzia: SSH — klucze i uprawnienia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-ssh-klucze", domain="narzedzia", level=2, lang="pl",
         title="Narzędzia: SSH — klucze i uprawnienia",
         prompt=("Dlaczego klucz prywatny musi mieć uprawnienia 600 i co przechowuje `known_hosts`? "
                 "Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("600", ["600", "tylko właściciel", "tylko wlasciciel", "chmod 600"]),
                       ("known_hosts", ["known_hosts", "klucz publiczny hosta", "odcisk", "fingerprint",
                                        "mitm", "man in the middle", "man-in-the-middle"])]),
         expect="600, bo SSH odmawia użycia klucza czytelnego dla innych (wyciek = przejęcie konta). "
                "`known_hosts` przechowuje klucze publiczne serwerów — chroni przed MITM.")
]


def fill() -> None:
    register(_T)
