"""android-h-glowne-watki — Android: praca w tle po wyjściu z aplikacji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-h-glowne-watki", domain="android", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android: praca w tle po wyjściu z aplikacji",
             prompt=(
                 "Aplikacja ma pobierać dane co godzinę, także gdy użytkownik jej nie otwiera. "
                 "Wyjaśnij, dlaczego zwykły wątek w tle przestaje działać i jakie mechanizmy są "
                 "przewidziane do takiej pracy."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["proces", "zabij", "ubij", "kill", "doze", "uśpien"],
                 ["workmanager", "work manager", "jobschduler", "jobscheduler", "job service"],
                 ["ograniczen", "constraint", "warunek", "sieć", "siec", "ładowanie"],
                 ["gwarancj", "gwarantuje", "niezawodn", "przetrwa restart", "po restarcie"],
                 ["period", "co godzin", "interwał", "interwal", "minimum"],
             ]),
             solution=(
                 "Zwykły WĄTEK żyje tylko w obrębie PROCESU, a system może go ZABIĆ w dowolnej "
                 "chwili — dodatkowo DOZE i App Standby ograniczają aktywność w tle. Do takiej "
                 "pracy służy WORKMANAGER (nad JobScheduler): deklaruje się OGRANICZENIA "
                 "(np. sieć, ładowanie) i daje GWARANCJĘ wykonania, bo zadanie PRZETRWA restart "
                 "urządzenia. Praca okresowa ma minimalny INTERWAŁ 15 minut, więc „co godzinę” jest "
                 "realne, ale dokładny moment nie jest gwarantowany."
             ),
             expect="Proces bywa ubijany; WorkManager z ograniczeniami przetrwa restart.")
]


def fill() -> None:
    register(_T)
