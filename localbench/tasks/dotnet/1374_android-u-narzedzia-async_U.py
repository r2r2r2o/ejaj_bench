"""android-u-narzedzia-async — Android: anulowanie pracy przy zniszczeniu ekranu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-narzedzia-async", domain="android", difficulty=5,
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
