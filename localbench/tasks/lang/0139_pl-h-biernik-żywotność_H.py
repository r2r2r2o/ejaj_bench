# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-biernik-żywotność
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""pl-h-biernik-żywotność — Polski: biernik a żywotność (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-biernik-żywotność", domain="polski", level=4, tags=["edge", "statyczna"],
             title="Polski: biernik a żywotność (hard)",
             prompt=(
                 "Wyjaśnij różnicę między „widzę kot” a „widzę kota” i podaj regułę biernika dla "
                 "rzeczowników męskich."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["dopełniacz", "dopelniacz", "genitive", "forma dopełniacz"],
                 ["żywotn", "zywotn", "animat"],
                 ["widzę kota", "kota"],
                 ["mianownik", "ta sama forma", "równa mianownikowi", "równa się mianownikowi"],
             ]),
             solution=(
                 "W liczbie pojedynczej biernik rzeczowników męskich ŻYWOTNYCH (osoby, zwierzęta) "
                 "jest równy DOPEŁNIACZOWI: „widzę KOTA” (nie „kot”). Rzeczowniki męskie "
                 "nieżywotne mają biernik równy MIANOWNIKOWI: „widzę stół”. Reguła jest "
                 "skrótem: „kota” dostaje wszystko, co żywe — stąd popularne „widzę kot” jest "
                 "błędem."
             ),
             expect="Żywotne: biernik = dopełniacz (kota); nieżywotne: biernik = mianownik (stół).")
]


def fill() -> None:
    register(_T)
