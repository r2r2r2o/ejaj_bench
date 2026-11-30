# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-v-ortogonalizacja
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""vec-v-ortogonalizacja — Wektory: ortogonalizacja Grama-Schmidta (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-v-ortogonalizacja", domain="wektory", level=5, tags=["statyczna"],
             title="Wektory: ortogonalizacja Grama-Schmidta (very hard)",
             prompt=(
                 'Masz dwa liniowo niezależne wektory, ale chcesz bazę ortogonalną. Opisz metodę i wyjaśnij, dlaczego odejmujemy rzut.'
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ['gram', 'schmidt', 'ortogonalizacj'],
                 ['odejmujemy', 'odjąć', 'usuwamy'],
                 ['składową', 'skladowa', 'równoległ'],
                 ['prostopadł', 'prostopadl'],
                 ['liniowo niezależn', 'liniowo niezalezn', 'niezerow'],
             ]),
             solution=(
                 "To ORTOGONALIZACJA Grama-Schmidta: bierzemy pierwszy wektor bez zmian, a od "
                 "drugiego ODEJMUJEMY jego RZUT na pierwszy. Dzięki temu usuwamy SKŁADOWĄ "
                 "równoległą i zostaje część PROSTOPADŁA. Wzór: u2 = v2 − (v2·u1 / u1·u1)·u1. "
                 "Wymóg: wektory muszą być LINIOWO NIEZALEŻNE (i NIEZEROWE), inaczej dostaniemy "
                 "zero."
             ),
             expect="""Gram-Schmidt: u2 = v2 − rzut na u1, bo odejmujemy składową równoległą.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: prostopadł, prostopadl, liniowo niezależn, liniowo niezalezn, niezerow.""")
]


def fill() -> None:
    register(_T)
