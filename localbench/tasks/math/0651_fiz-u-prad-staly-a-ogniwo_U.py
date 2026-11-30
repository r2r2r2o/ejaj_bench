# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-u-prad-staly-a-ogniwo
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
"""fiz-u-prad-staly-a-ogniwo — Fizyka: dlaczego moc na oporze wewnętrznym rośnie (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='fiz-u-prad-staly-a-ogniwo', domain='fizyka',
             level=6,
             tags=[],
             title='Fizyka: dlaczego moc na oporze wewnętrznym rośnie (U)',
             prompt='Bateria ma siłę elektromotoryczną E i opór wewnętrzny r. Moc wydzielana na oporze wewnętrznym rośnie, gdy zewnętrzny opór maleje — nawet gdy napięcie na zaciskach spada. Wyjaśnij i podaj, kiedy na zewnątrz wydziela się moc największa.',
             max_tokens=1100,
             evaluator=must_have([
                 ['prąd', 'prad', 'natężeni', 'natezeni'],
                 ['i²·r', 'i2·r', 'kwadratem prądu', 'kwadratem pradu', 'p = i'],
                 ['r = r', 'równy r', 'rowny r', 'pochodna zeruje'],
             ]),
             solution='Prąd w obwodzie to I = E/(R + r), więc malejący opór zewnętrzny R zwiększa NATĘŻENIE. Moc na OPORZE WEWNĘTRZNYM to P = I²·r, więc rośnie z kwadratem prądu — nawet gdy napięcie na zaciskach (E - I·r) spada. Maksimum mocy na zewnątrz wypada, gdy R jest RÓWNY r (dowód: P(R) = E²R/(R+r)², pochodna zeruje się przy R = r). Wtedy na zewnątrz wydziela się dokładnie POŁOWA mocy całkowitej, czyli SPRAWNOŚĆ wynosi 50% — i to jest optimum energetyczne, ale nie optimum sprawności. Dlatego ogniwa dobiera się do obciążenia: przy R >> r sprawność rośnie, ale moc oddawana maleje. Ten sam rachunek wyjaśnia, dlaczego zwieranie baterii grzeje ją mocno.', expect="""Prąd w obwodzie to I = E/(R + r), więc malejący opór zewnętrzny R zwiększa NATĘŻENIE. Moc na OPORZE WEWNĘTRZNYM to P = I²·r, więc rośnie z kwadratem prądu — nawet gdy napięcie na zaciskach (E - I·r) spada. Maksimum mocy na zewnątrz wypada, gdy R jest RÓWNY r (dowód: P(R) = E²R/(R+r)², pochodna zeruje się przy R = r). Wtedy na zewnątrz wydziela się dokładnie POŁOWA mocy całkowitej, czyli SPRAWNOŚĆ wynosi 50% — i to jest optimum energetyczne, ale nie optimum sprawności. Dlatego ogniwa dobiera się do obciążenia: przy R >> r sprawność rośnie, ale moc oddawana maleje. Ten sam rachunek wyjaśnia, dlaczego zwieranie baterii grzeje ją mocno.""")
]


def fill() -> None:
    register(_T)
