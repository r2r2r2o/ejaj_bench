# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-koty-ogon
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""basic-koty-ogon — Logika: prosta dedukcja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-koty-ogon", domain="logika", level=1, lang="pl", title="Logika: prosta dedukcja",
         prompt=("Wszystkie koty mają ogony. Filemon jest kotem. Czy Filemon ma ogon? Odpowiedz `Tak` lub `Nie` "
                 "i podaj jedno zdanie uzasadnienia."),
         max_tokens=200, evaluator=kw([("tak", ["tak", "yes"]), ("uzasadnienie", ["kot", "filemon", "wniosk", "sylogizm"])]),
         expect="Tak — Filemon jest kotem, a wszystkie koty mają ogony.")
]


def fill() -> None:
    register(_T)
