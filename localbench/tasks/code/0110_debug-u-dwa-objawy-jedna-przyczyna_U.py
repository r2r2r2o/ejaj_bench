# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-u-dwa-objawy-jedna-przyczyna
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
"""debug-u-dwa-objawy-jedna-przyczyna — Debug: dwa różne objawy, jedna przyczyna (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-u-dwa-objawy-jedna-przyczyna', domain='debug',
             level=6,
             tags=[],
             title='Debug: dwa różne objawy, jedna przyczyna (U)',
             prompt='Po wdrożeniu raporty pokazują zaniżone sumy, a równocześnie czas odpowiedzi wzrósł trzykrotnie. Nikt nie zmieniał logiki sumowania. Jaka jedna zmiana może tłumaczyć oba objawy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['filtr', 'uprawnie', 'join', 'złączen', 'zlaczen', 'wiersz', 'dane'],
                 ['mniej', 'odrzuc', 'pomija', 'uby', 'wyklucz'],
                 ['koszt', 'woln', 'wydłuż', 'wydluz', 'spowal'],
                 ['porówn', 'porown', 'diagnost', 'profil', 'plan', 'sprawd'],
             ]),
             expect="""Na przykład dodany FILTR uprawnień ODRZUCA część WIERSZY przed sumowaniem, a jego KOSZTOWNA funkcja wydłuża czas. To hipoteza: porównaj dane wejściowe i filtry przed i po wdrożeniu oraz profil i plan wykonania. Sam brak zwykłego indeksu może spowolnić zapytanie, ale nie powinien zmieniać poprawnego wyniku agregacji.""", solution=("Na przykład dodany FILTR uprawnień ODRZUCA część WIERSZY przed "
                       "sumowaniem, a jego KOSZTOWNA funkcja wydłuża czas. To hipoteza: "
                       "porównaj dane wejściowe i filtry przed i po wdrożeniu oraz profil "
                       "i plan wykonania. Sam brak zwykłego indeksu może spowolnić zapytanie, "
                       "ale nie powinien zmieniać poprawnego wyniku agregacji."))
]


def fill() -> None:
    register(_T)
