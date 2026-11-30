# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-vigenere
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=a88e4610573bfb95
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""crypto-vigenere — Kryptografia: szyfr Vigenère'a

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-vigenere", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: szyfr Vigenère'a",
         prompt=("Zaszyfruj `ATTACKATDAWN` szyfrem Vigenère'a z kluczem `LEMON` (A=0). "
                 "Format: `Szyfrogram: <WIELKIE_LITERY>`."),
         max_tokens=300,
         evaluator=kw([("szyfrogram", ["lxfopvefrnhr"])]),
         expect="Szyfrogram: LXFOPVEFRNHR.")
]


def fill() -> None:
    register(_T)
