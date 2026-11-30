# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-u-watki-a-glowny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""androidsdk-u-watki-a-glowny — Android SDK: sieć w wątku głównym (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='androidsdk-u-watki-a-glowny', domain='androidsdk',
             level=6,
             tags=['statyczna'],
             title='Android SDK: sieć w wątku głównym (U)',
             prompt='Aplikacja działa, ale przy żądaniu sieciowym na chwilę zastyga, a na nowszych wersjach systemu wywołanie kończy się wyjątkiem. Co jest regułą i jak to poprawić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['główn', 'glown', 'main'],
                 ['zastyg', 'egzekwowana', 'inaczej egzekwowana'],
                 ['puli wątków', 'puli watkow', 'executor', 'wątku roboczym', 'dispatchers.io', 'withcontext'],
                 ['wątek główny ma tylko', 'wynik ma być dostarczony', 'dostarczony', 'dispatchers.main', 'wraca na main', 'wraca na wątek główny'],
             ]),
             solution='Reguła systemu: operacje sieciowe i inne długie zadania nie mogą być wykonywane w WĄTKU GŁÓWNYM (interfejsu). Na nowszych wersjach wywołanie sieci w wątku głównym kończy się WYJĄTKIEM, a wcześniej objawiało się zastyganiem — to ta sama zasada, tylko inaczej egzekwowana. Poprawka: przenieść pracę do WĄTKU ROBOCZEGO (pula wątków, executor) albo użyć KORUTYN i asynchroniczności, a wynik przekazać do wątku głównego dopiero przy aktualizacji interfejsu. Trzeba też obsłużyć błędy i anulowanie. Zasada: wątek główny ma tylko rysować i obsługiwać dotknięcia, a wynik ma być dostarczony, nie „dociągnięty”.', expect="""Reguła systemu: operacje sieciowe i inne długie zadania nie mogą być wykonywane w WĄTKU GŁÓWNYM (interfejsu). Na nowszych wersjach wywołanie sieci w wątku głównym kończy się WYJĄTKIEM, a wcześniej objawiało się zastyganiem — to ta sama zasada, tylko inaczej egzekwowana. Poprawka: przenieść pracę do WĄTKU ROBOCZEGO (pula wątków, executor) albo użyć KORUTYN i asynchroniczności, a wynik przekazać do wątku głównego dopiero przy aktualizacji interfejsu. Trzeba też obsłużyć błędy i anulowanie. Zasada: wątek główny ma tylko rysować i obsługiwać dotknięcia, a wynik ma być dostarczony, nie „dociągnięty”.""")
]


def fill() -> None:
    register(_T)
