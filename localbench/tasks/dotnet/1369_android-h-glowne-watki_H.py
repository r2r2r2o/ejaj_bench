# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-h-glowne-watki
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
"""android-h-glowne-watki — Android: praca w tle po wyjściu z aplikacji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-h-glowne-watki", domain="android", level=4,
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
             expect="""Proces bywa ubijany; WorkManager z ograniczeniami przetrwa restart.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: period, co godzin, interwał, interwal, minimum.""")
]


def fill() -> None:
    register(_T)
