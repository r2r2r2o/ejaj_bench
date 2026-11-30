# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-u-objętość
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""vec-u-objętość — Wektory: objętość równoległościanu (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-u-objętość", domain="wektory", level=6,
             title="Wektory: objętość równoległościanu (ultra hard)",
             prompt=(
                 "a = (1, 2, 3), b = (2, 1, 0), c = (0, 3, 1).\n"
                 "a) Oblicz iloczyn mieszany (a × b) · c.\n"
                 "b) Jaka jest objętość równoległościanu na tych wektorach?\n"
                 "c) Czy wektory są współpłaszczyznowe? Uzasadnij.\n"
                 "d) Jak zmieni się znak wyniku, gdy zamienisz b i c?"
             ),
             max_tokens=1350,
             evaluator=vector_review(must_have([
                 ["15"],
                 ["objętość", "objetosc", "|15|"],
                 ["nie są współpłaszczyznowe", "nie sa wspolplaszczyznowe", "nie są", "nie sa"],
                 ["liniowo niezależn", "liniowo niezalezn", "niezależn", "niezalezn"],
                 ["−15", "-15", "przeciwn", "zmienia znak"],
                 ["antysymetryczn", "antysymetrycz", "znak"],
             ]), 'triple'),
             solution=(
                 'a × b dla a = (1, 2, 3) i b = (2, 1, 0): składowa x = 2·0 − 3·1 = −3, '
                 'y = 3·2 − 1·0 = 6, z = 1·1 − 2·2 = −3, czyli a × b = (−3, 6, −3). '
                 'Iloczyn mieszany (a × b) · c = (−3)·0 + 6·3 + (−3)·1 = 0 + 18 − 3 = 15.\n'
                 'b) Objętość równoległościanu = |15| = 15.\n'
                 'c) NIE są współpłaszczyznowe: iloczyn mieszany jest różny od zera, '
                 'więc wektory są liniowo niezależne (rozpinają trzy wymiary).\n'
                 'd) Zamiana b i c zmienia znak na −15, bo iloczyn mieszany jest '
                 'antysymetryczny; objętość pozostaje 15.'
             ),
             expect="""15; objętość 15; nie współpłaszczyznowe; zamiana b i c zmienia znak.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie są współpłaszczyznowe, nie sa wspolplaszczyznowe, nie są, nie sa, liniowo niezależn, liniowo niezalezn, niezależn, niezalezn.""")
]


def fill() -> None:
    register(_T)
