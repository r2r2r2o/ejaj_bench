# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-xor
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
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""crypto-xor — Kryptografia: XOR (klucz jednorazowy)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-xor", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: XOR (klucz jednorazowy)",
         prompt=("Zaszyfruj bajt 0x41 przez XOR z kluczem 0x20. Podaj wynik szesnastkowo i wyjaśnij jednym "
                 "zdaniem, dlaczego klucz jednorazowy musi być jednorazowy. "
                 "Format: `Wynik: 0x<hex>` + jedno zdanie."),
         max_tokens=300,
         evaluator=kw([("XOR", ["0x61", "61"]),
                       ("klucz jednorazowy", ["ponowne użycie", "ponowne uzycie", "wielokrotn",
                                              "odzyska", "ujawni", "ujawnia", "xor dwóch",
                                              "xor dwoch", "kryptoanaliz"])]),
         expect="Wynik: 0x61 — przy ponownym użyciu klucza XOR dwóch szyfrogramów znosi klucz i ujawnia "
                "relację między tekstami jawnymi.")
]


def fill() -> None:
    register(_T)
