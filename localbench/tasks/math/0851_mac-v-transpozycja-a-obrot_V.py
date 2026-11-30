# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mac-v-transpozycja-a-obrot
# verifier_kind=consistency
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
"""mac-v-transpozycja-a-obrot — Macierze: transpozycja obrotu to obrót odwrotny (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='mac-v-transpozycja-a-obrot', domain='macierze',
             level=5,
             tags=[],
             title='Macierze: transpozycja obrotu to obrót odwrotny (V)',
             prompt='Macierz obrotu o kąt θ po transpozycji obraca o −θ. Jakie własności z tego wynikają i jak tanio odwrócić taką macierz?',
             max_tokens=950,
             evaluator=must_have([
                 ['macierz jednostkowa', 'jednostkowa'],
                 ['wyznacznik', 'det r', 'bezwzględna wartość'],
                 ['bez dzielenia', 'przepisania elementów', 'przepisanie elementow'],
                 ['stabiln', 'wzmocnienia błędów', 'wzmocnienie bledow'],
             ]),
             solution='Transpozycja zamienia wiersze z kolumnami. Dla macierzy obrotu R(θ) transponowana R(θ)^T obraca w ODWROTNYM kierunku, czyli o kąt −θ, a to jest dokładnie macierz obrotu o kąt przeciwny: R(θ)^T = R(−θ). Iloczyn R(θ)·R(−θ) to obrót o zero, czyli macierz jednostkowa. Stąd R(θ)^T·R(θ) = I, a to jest definicja macierzy ORTOGONALNEJ. Wniosek: dla macierzy obrotu transpozycja JEST macierzą ODWROTNĄ, więc odwracanie sprowadza się do przepisania elementów — bez wyznacznika i bez dzielenia. To ta sama własność, która czyni obroty numerycznie stabilnymi: nie ma tu wzmocnienia błędów, bo |det R| = 1.',
             expect='Transpozycja zamienia wiersze z kolumnami.')
]


def fill() -> None:
    register(_T)
