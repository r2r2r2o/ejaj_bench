# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-liczba-mnoga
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""pl-h-liczba-mnoga — Polski: liczba mnoga rzeczowników męskich (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-liczba-mnoga", domain="polski", level=4, tags=["edge", "statyczna"],
             title="Polski: liczba mnoga rzeczowników męskich (hard)",
             prompt=(
                 'Dlaczego przy rzeczownikach oznaczających osoby mówimy inaczej niż przy nazwach przedmiotów? Wyjaśnij regułę dla mianownika liczby mnogiej rodzaju męskiego.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['męskoosobow', 'meskoosobow', 'personal'],
                 ['męskonieżywotn', 'meskoniezywotn', 'męskorzeczow', 'meskorzeczow'],
                 ['ci studenci', 'ci studenci', 'zaimek ci'],
                 ['te stoły', 'te komputery', 'zaimek te'],
             ]),
             solution=(
                 "W mianowniku liczby mnogiej rodzaj męski dzieli się na MĘSKOOSOBOWY i "
                 "NIEmęskoosobowy (męskorzeczowy). Męskoosobowe (ludzie) biorą zaimek `ci` i "
                 "końcówki osobowe: „CI STUDENCI”, „ci lekarze”. Rzeczowniki męskonieżywotnie "
                 "biorą `te`: „TE stoły”, „te komputery”. Wybór zależy więc od tego, czy "
                 "oznaczamy osoby, a nie od brzmienia."
             ),
             expect="""Męskoosobowe → ci (studenci), męskonieżywotnie → te (stoły).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: ci studenci, ci studenci, zaimek ci, te stoły, te komputery, zaimek te.""")
]


def fill() -> None:
    register(_T)
