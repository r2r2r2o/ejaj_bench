# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-u-narzedzia-async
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""android-u-narzedzia-async — Android: anulowanie pracy przy zniszczeniu ekranu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-narzedzia-async", domain="android", level=6,
             tags=["statyczna"],
             title="Android: anulowanie pracy przy zniszczeniu ekranu",
             prompt=(
                 "Ekran startuje długie pobieranie danych; użytkownik wychodzi, a odpowiedź wraca "
                 "i próbuje odświeżyć widok, który już nie istnieje. Opisz trzy różne mechanizmy "
                 "rozwiązania i ich konsekwencje dla cyklu życia."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["lifecyclescope", "repeatonlifecycle", "lifecycle", "zakres cyklu"],
                 ["viewmodel", "view model", "przetrwa", "poza widokiem"],
                 ["anulow", "cancel", "przerw", "job.cancel"],
                 ["flus", "conflate", "kolejk", "backpressure", "odrzuc"],
                 ["stan", "stateflow", "livedata", "obserw", "subskryb"],
             ]),
             solution=(
                 "Trzy podejścia. (1) LIFECYCLESCOPE/REPEATONLIFECYCLE: praca startuje w zakresie "
                 "widoku i jest AUTOMATYCZNIE ANULOWANA przy zniszczeniu — proste, ale traci "
                 "wynik przy obrocie. (2) VIEWMODEL: praca żyje w modelu, który PRZETRWA rekreację; "
                 "widok tylko OBSERWUJE wynik przez STATEFLOW/LIVEDATA, więc spóźniona odpowiedź "
                 "nikogo nie dotyka. (3) Ręczne ANULOWANIE zadania w onDestroy — działa, ale "
                 "łatwo o wyciek i o wyścig. Dla strumieni dochodzi FLUS/CONFLATE, gdy wyniki "
                 "przychodzą szybciej, niż widok je konsumuje."
             ),
             expect="LifecycleScope, ViewModel ze StateFlow, ręczne anulowanie; backpressure.")
]


def fill() -> None:
    register(_T)
