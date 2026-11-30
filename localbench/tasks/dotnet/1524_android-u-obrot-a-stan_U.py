# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-u-obrot-a-stan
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
"""android-u-obrot-a-stan — Android: obrót ekranu gubi dane formularza (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='android-u-obrot-a-stan', domain='android',
             level=6,
             tags=['statyczna'],
             title='Android: obrót ekranu gubi dane formularza (U)',
             prompt='Po obrocie ekranu formularz jest pusty albo stan wraca do początkowego. Jak zachować stan i czym to się różni od zapisu trwałego?',
             max_tokens=1100,
             evaluator=must_have([
                 ['zapisz stan', 'savedinstancestate', 'onsaveinstancestate'],
                 ['obrót', 'obrot', 'konfiguracj', 'odtworz'],
                 ['viewmodel', 'przetrwa'],
                 ['trwał', 'trwal', 'baz', 'plik', 'proces'],
             ]),
             solution='Obrót ekranu niszczy aktywność i tworzy nową, więc stan w polach ginie. Rozwiązania: (1) zachować stan w mechanizmie systemowym (ZAPISZ STAN instancji) — dobry dla małych danych, które trzeba odtworzyć po ODTWORZENIU; (2) trzymać stan w VIEWMODEL, który PRZETRWA zmianę konfiguracji; (3) dla danych, które mają zostać po zamknięciu aplikacji, użyć zapisu TRWAŁEGO (baza, plik, preferencje). To trzy różne poziomy: zmiana konfiguracji, cykl życia procesu i trwałość danych. Zasada: nie trzymać istotnego stanu wyłącznie w aktywności, a wybierać mechanizm zależnie od tego, jak długo stan ma żyć.', expect="""Obrót ekranu niszczy aktywność i tworzy nową, więc stan w polach ginie. Rozwiązania: (1) zachować stan w mechanizmie systemowym (ZAPISZ STAN instancji) — dobry dla małych danych, które trzeba odtworzyć po ODTWORZENIU; (2) trzymać stan w VIEWMODEL, który PRZETRWA zmianę konfiguracji; (3) dla danych, które mają zostać po zamknięciu aplikacji, użyć zapisu TRWAŁEGO (baza, plik, preferencje). To trzy różne poziomy: zmiana konfiguracji, cykl życia procesu i trwałość danych. Zasada: nie trzymać istotnego stanu wyłącznie w aktywności, a wybierać mechanizm zależnie od tego, jak długo stan ma żyć.""")
]


def fill() -> None:
    register(_T)
