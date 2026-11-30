# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=python-h-domyslny-argument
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""python-h-domyslny-argument — Python: wspólny argument domyślny (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='python-h-domyslny-argument', domain='python', level=4, tags=["edge"],
             title='Python: wspólny argument domyślny (H)',
             prompt='Funkcja def f(x, acc=[]) zwraca różne wyniki przy kolejnych wywołaniach. Dlaczego i jaka jest poprawna konstrukcja?',
             max_tokens=900,
             evaluator=must_have([
                 ['domysln', 'domyśln', 'wspólny', 'wspolny'],
                 ['raz', 'przy definicji', 'definicji'],
                 ['none'],
                 ['if acc is none', 'acc is none', 'nowa lista', 'nową listę', 'nowa pust'],
             ]),
             solution='Argument DOMYŚLNY jest obliczany RAZ, przy DEFINICJI funkcji, a nie przy każdym wywołaniu — więc wszystkie wywołania współdzielą TĘ SAMĄ listę, którą poprzednie modyfikowały. To nie błąd języka, a konsekwencja tego, że wartości domyślne są przechowywane w obiekcie funkcji (f.__defaults__). Poprawna konstrukcja: def f(x, acc=None) i wewnątrz „if acc is None: acc = []” — dopiero wtedy każda pusta lista jest nowa. Ten sam wzorzec dotyczy słowników i zbiorów. Jeśli natomiast ŚWIADOMIE chcesz pamiętać stan między wywołaniami (cache, memoizacja), ten mechanizm bywa użyteczny — ale trzeba go wtedy opisać i zabezpieczyć przed współbieżnością. Warto sprawdzić f.__defaults__ w debuggerze: to najszybsza diagnoza.',
             expect='Wartość domyślna jest tworzona raz przy definicji, więc kolejne wywołania dzielą tę samą listę. Poprawnie: acc=None i „if acc is None: acc = []”.')
]


def fill() -> None:
    register(_T)
