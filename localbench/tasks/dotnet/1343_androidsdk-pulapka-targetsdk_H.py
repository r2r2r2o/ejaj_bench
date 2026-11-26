"""androidsdk-pulapka-targetsdk — Android SDK: pułapka podniesienia targetSdk

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-pulapka-targetsdk", domain="androidsdk", kind="text", difficulty=3,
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
