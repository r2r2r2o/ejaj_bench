# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-adb
# verifier_kind=consistency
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
"""androidsdk-adb — Android SDK: adb — instalacja i logi

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _android_adb_eval(text: str, _reference: str = "") -> tuple[float, str]:
    """Kontrola statyczna pięciu poleceń i typowych opisów kierunku reverse."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    checks = [bool(re.search(pattern, body)) for pattern in (
        r"\badb\s+devices\b", r"\badb\s+install\b", r"\bam\s+start\b",
        r"\blogcat\b", r"\bscreencap\b")]
    # Osobno wymagamy reverse oraz wskazania urządzenie -> komputer/host.
    direction = bool(re.search(r"(?:urzadzeni\w*|telefon\w*|device).{0,100}(?:na host|wskazuje host|do host|do komputer|na komputer|na hosta)", body, re.S))
    direction |= bool(re.search(r"(?:urzadzeni\w*|telefon\w*|device).{0,100}(?:dostep|laczy|laczyc).{0,80}(?:host|komputer)", body, re.S))
    direction |= bool(re.search(r"(?:host|komputer).{0,80}(?:udostepnia|dostepn\w*).{0,80}(?:urzadzeni|telefon)", body, re.S))
    reverse = bool(re.search(r"\badb\s+reverse\b", body)) and direction
    score = (sum(checks) + int(reverse)) / 6
    # Pięć poprawnych poleceń nie zastępuje wyjaśnienia kierunku reverse.
    if not reverse:
        score = min(score, 0.5)
    return round(score, 2), f"polecenia={sum(checks)}/5, kierunek reverse={reverse}"

_T: list[Task] = [
    Task(key="androidsdk-adb", domain="androidsdk", kind="text", level=2,
             tags=["statyczna"],
             title="Android SDK: adb — instalacja i logi",
             prompt=("Podaj polecenia `adb` do: listy urządzeń, instalacji APK, uruchomienia Activity, "
                     "podglądu logów i zrzutu ekranu. Wyjaśnij, co robi `adb reverse`."),
             max_tokens=1000,
             evaluator=_android_adb_eval,
             expect="`adb devices`, `adb install app.apk`, `adb shell am start -n pakiet/.Activity`, "
                    "`adb logcat`, `adb exec-out screencap -p > ekran.png`. `adb reverse tcp:8080 "
                    "tcp:8080` sprawia, że `localhost:8080` na urządzeniu wskazuje host — przydatne "
                    "do testów lokalnego API.",
             solution="adb devices / adb install app.apk / adb shell am start -n com.app/.MainActivity / "
                      "adb logcat / adb exec-out screencap -p > screen.png. adb reverse tcp:8080 "
                      "tcp:8080 mapuje port urządzenia na host (test lokalnego backendu).")
]


def fill() -> None:
    register(_T)
