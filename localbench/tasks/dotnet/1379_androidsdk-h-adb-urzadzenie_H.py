"""androidsdk-h-adb-urzadzenie — Android SDK: urządzenie niewidoczne dla adb

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-h-adb-urzadzenie", domain="androidsdk", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android SDK: urządzenie niewidoczne dla adb",
             prompt=(
                 "Po podłączeniu telefonu narzędzie adb nie widzi urządzenia, choć system je "
                 "rozpoznaje. Opisz typowe przyczyny i kolejność sprawdzeń."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["debugowani", "usb debugging", "tryb develop", "opcje programist"],
                 ["autoryzacj", "klucz", "rsa", "odcisk", "zezwol", "zaufaj"],
                 ["sterownik", "driver", "windows", "zainstaluj"],
                 ["restart", "kill-server", "serwer", "usb"],
                 ["ptp", "mtp", "tryb plik", "tryb połączenia"],
             ]),
             solution=(
                 "Kolejność: (1) DEBUGOWANIE USB włączone w OPCJACH PROGRAMISTY; (2) na ekranie "
                 "telefonu musi pojawić się prośba o AUTORYZACJĘ KLUCZA RSA — jej brak to "
                 "najczęstsza przyczyna; (3) STEROWNIK urządzenia w systemie (na Windows); "
                 "(4) restart SERWERA adb (kill-server) i inny port USB; (5) tryb połączenia — "
                 "PTP zamiast MTP bywa konieczny na starszych urządzeniach."
             ),
             expect="Debugowanie USB, autoryzacja RSA, sterownik, kill-server, tryb PTP.")
]


def fill() -> None:
    register(_T)
