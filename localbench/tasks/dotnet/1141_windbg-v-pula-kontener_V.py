"""windbg-v-pula-kontener — WinDbg: proces znika bez zapisu w logach aplikacji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-v-pula-kontener", domain="windbg", difficulty=4,
             tags=["statyczna"],
             title="WinDbg: proces znika bez zapisu w logach aplikacji",
             prompt=(
                 "Aplikacja w kontenerze uruchamia się ponownie bez śladu w logach. Opisz, jak "
                 "ustalić, czy problem jest w aplikacji, czy poza nią — na co patrzeć: kod "
                 "wyjścia i sygnał, limity pamięci oraz dziennik gospodarza — i jakie dane trzeba "
                 "zabezpieczyć, żeby nie zginęły razem z procesem."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["status", "zakończ", "przerw", "sygnal"],
                 ["oom", "zabity", "zabici", "wyczerpan", "przekrocz"],
                 ["sterown", "systemow", "host", "warstw"],
                 ["zrzut", "dump", "konfiguracj", "włącz", "wlacz", "poza kontener"],
             ]),
             solution=(
                 "Najpierw KOD WYJŚCIA/STATUS i SYGNAŁ: gwałtowne zakończenie bez wpisu zwykle "
                 "znaczy, że proces został ZABITY z zewnątrz, a nie że sam się zakończył — typowo "
                 "przez LIMIT PAMIĘCI (OOM) albo RESTART zarządzany przez środowisko. Dane "
                 "potrzebne: LOGI oraz DZIENNIK ZDARZEŃ na poziomie SYSTEMU (nie tylko "
                 "aplikacji), metryki zużycia PAMIĘCI na tle LIMITU, oraz ZRZUT/DANE zapisane na "
                 "zewnątrz, bo plik "
                 "wewnątrz kontenera ginie razem z nim. Wniosek: brak wpisu w LOG-u aplikacji to "
                 "sygnał, że patrzy się na złą warstwę — najpierw ustalić, kto zakończył proces, "
                 "potem szukać przyczyny w kodzie."
             ),
             expect="Kod wyjścia/sygnał, limity pamięci OOM, logi gospodarza; zrzuty zapisywać poza kontenerem.")
]


def fill() -> None:
    register(_T)
