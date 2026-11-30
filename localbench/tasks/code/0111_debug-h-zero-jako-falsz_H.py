# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-h-zero-jako-falsz
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""debug-h-zero-jako-falsz — Debug: zero i pusty napis w warunku (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-h-zero-jako-falsz', domain='debug', level=4, tags=["edge"],
             title='Debug: zero i pusty napis w warunku (H)',
             prompt='Funkcja zwraca 0 przy poprawnym wyniku, ale kod wchodzi w gałąź błędu. Co jest przyczyną i jak to naprawić? Fragment: if not policz(): return blad().',
             max_tokens=900,
             evaluator=must_have([
                 ['0 jest fałszem', 'zero jest fałszem', 'falsy', 'fałszem', 'falszem'],
                 ['is none', 'is not none', '== 0', 'porownaj z none', 'porównaj z none'],
                 ['brak rozroznienia', 'brak rozróżnienia', 'nie odroznia', 'nie odróżnia', 'myl'],
                 ['graniczn', 'przypadk', 'test'],
             ]),
             solution='PRZYCZYNA: w Pythonie 0 (i pusty napis, i pusta lista) jest FAŁSZEM w kontekście logicznym. Wyrażenie „if not policz()” nie odróżnia „funkcja zwróciła 0, czyli poprawny wynik” od „funkcja zwróciła None, czyli nie policzyła”. To BRAK ROZRÓŻNIENIA między brakiem wartości a wartością zerową. Naprawa: porównuj jawnie — „if policz() is None” albo „if wynik is None”. Jeżeli funkcja może zwrócić None jako sygnał błędu, warto zamiast tego rzucić wyjątek: wtedy żadna poprawna wartość (w tym 0) nie może zostać pomylona z błędem. Do kompletu TEST PRZYPADKU GRANICZNEGO: wynik 0 musi przechodzić jako sukces.',
             expect='0 jest w Pythonie fałszem; „if not f()” myli brak wyniku z wynikiem zerowym. Naprawa: „is None” albo wyjątek, plus test przypadku z wynikiem 0.')
]


def fill() -> None:
    register(_T)
