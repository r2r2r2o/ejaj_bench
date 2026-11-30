# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-h-adb-urzadzenie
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
"""androidsdk-h-adb-urzadzenie — Android SDK: urządzenie niewidoczne dla adb

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-h-adb-urzadzenie", domain="androidsdk", level=4,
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
