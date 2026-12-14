# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-wiek-odwrotnie
# verifier_kind=structured
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=7a61b53701befdae
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""edge-wiek-odwrotnie — Pułapka: ile lat ma siostra

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.ext import has_num
from localbench.tasks._internal.single_answer import keep_attributes, single_answer

_T: list[Task] = [
    Task(key="edge-wiek-odwrotnie", domain="logika", level=2, lang="pl", tags=["edge"],
         title="Pułapka: ile lat ma siostra",
         prompt=("Gdy miałem 6 lat, moja siostra miała połowę mojego wieku. Teraz mam 40 lat. Ile ma siostra? "
                 "Format: `Siostra: <liczba> lat`."),
         max_tokens=250,
         # Jeden wynik przy `Siostra:` (karta 143 core-v1); atrybuty dotychczasowego has_num zostają.
         evaluator=keep_attributes(single_answer(number_is(37), strict_label=True), has_num(37, 1e-9, ["lat", "37"])),
         expect="Siostra: 37 lat — różnica wieku to 3 lata i jest stała (nie 20!).")
]


def fill() -> None:
    register(_T)
