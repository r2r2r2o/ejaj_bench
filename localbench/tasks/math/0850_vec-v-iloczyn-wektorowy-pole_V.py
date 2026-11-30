# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-v-iloczyn-wektorowy-pole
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
"""vec-v-iloczyn-wektorowy-pole — Wektory: iloczyn wektorowy a pole (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key='vec-v-iloczyn-wektorowy-pole', domain='wektory',
             level=5,
             tags=[],
             title='Wektory: iloczyn wektorowy a pole (V)',
             prompt='Trójkąt rozpięty na dwóch wektorach ma wierzchołki w punkcie zaczepienia i na końcach wektorów. Jak policzyć jego pole i dlaczego połowa, a nie całość?',
             max_tokens=950,
             evaluator=vector_review(must_have([
                 ['iloczyn wektorowy', 'iloczynu wektorowego', 'cross'],
                 ['prostopadł', 'prostopadl', 'prostopadły do obu'],
                 ['przekątn', 'przekatn', 'dwa razy'],
                 ['równoległobok', 'rownoleglobok', 'wyznacznik'],
             ]), 'triangle'),
             solution='Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: P = ½·|a × b|. Skąd połowa: iloczyn wektorowy daje wektor PROSTOPADŁY do obu, a jego długość równa się polu RÓWNOLEGŁOBOKU rozpiętego na tych wektorach — a trójkąt z przekątną to dokładnie połowa tego równoległoboku. W dwu wymiarach wystarczy wartość bezwzględna wyznacznika: ½·|x1·y2 - x2·y1|. Uwaga na kolejność: a × b i b × a mają przeciwne zwroty, więc znak mówi o orientacji, a pole bierze się z wartości bezwzględnej.',
             expect="""Pole trójkąta to POŁOWA długości ILOCZYN WEKTOROWY dwu boków wychodzących z jednego wierzchołka: P = ½·|a × b|.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: prostopadł, prostopadl, prostopadły do obu, przekątn, przekatn, dwa razy, równoległobok, rownoleglobok, wyznacznik.""")
]


def fill() -> None:
    register(_T)
