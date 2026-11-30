# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-pulapka-targetsdk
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
"""androidsdk-pulapka-targetsdk — Android SDK: pułapka podniesienia targetSdk

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-pulapka-targetsdk", domain="androidsdk", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="Android SDK: pułapka podniesienia targetSdk",
             prompt=("Aplikacja działała stabilnie, ale po podniesieniu poziomu docelowego API "
                     "zaczęła być zabijana w tle i nie może wyświetlić komunikatu. Podaj dwie "
                     "konkretne zmiany platformy, które to sprawiły (jedna dotyczy pracy w tle, "
                     "druga wyświetlania komunikatów), i opisz, jak je obsłużyć — łącznie z "
                     "uzyskaniem zgody użytkownika."),
             max_tokens=1050,
             evaluator=must_have([
                 [["targetsdk", "target sdk"]],
                 [["uprawnien", "permission", "background", "w tle"]],
                 [["powiadomien", "notification", "post_notifications", "kanal", "kanał"]],
                 [["requestpermissions", "runtime permission", "foreground", "workmanager"]],
             ]),
             expect="Od API 33 powiadomienia wymagają runtime permission POST_NOTIFICATIONS. "
                    "Praca w tle jest ograniczana (doze, background execution limits) — trzeba użyć "
                    "WorkManager/Foreground Service i zadeklarować typ usługi; lokalizacja w tle "
                    "wymaga ACCESS_BACKGROUND_LOCATION. Podniesienie targetSdk włącza te zachowania "
                    "— trzeba je obsłużyć, zanim trafią na produkcję.",
             solution="POST_NOTIFICATIONS (API 33) to uprawnienie runtime — trzeba requestPermissions "
                      "i kanału powiadomień. Praca w tle: ograniczenia doze/background limits → "
                      "WorkManager albo foreground service z typem; lokalizacja w tle wymaga "
                      "ACCESS_BACKGROUND_LOCATION. targetSdk włącza nowe zachowania — testuj przed "
                      "wypuszczeniem.")
]


def fill() -> None:
    register(_T)
