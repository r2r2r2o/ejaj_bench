# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-hash-sol
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""crypto-hash-sol — Kryptografia: sól w hashowaniu haseł

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="crypto-hash-sol", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: sól w hashowaniu haseł",
         prompt=("Dlaczego do haseł używa się soli (salt) i wolnych funkcji (bcrypt/argon2) zamiast samego "
                 "SHA-256? Podaj dwa powody."),
         max_tokens=400,
         evaluator=kw([("sól", ["sól", "sol ", "sol.", "unikaln", "losow"]),
                       ("tęczowe tablice", ["tęczow", "teczow", "rainbow", "gotow", "precomput",
                                            "słownikow", "slownikow"]),
                       ("wolna funkcja", ["wolniejsz", "wolny", "wolne", "koszt", "iterac", "liczbę rund",
                                          "liczbe rund", "argon", "bcrypt"])]),
         expect="Sól nadaje unikalne hashe (blokuje tęczowe tablice i identyczne hashe), a wolna funkcja "
                "z kosztem/iteracjami utrudnia atak siłowy.")
]


def fill() -> None:
    register(_T)
