# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-struktura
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
"""androidsdk-struktura — Android SDK: struktura katalogów i poziomy API

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _android_sdk_structure(text: str, _reference: str = "") -> tuple[float, str]:
    """Statycznie sprawdza katalogi oraz osobne objaśnienia trzech poziomów."""
    import re
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or "").lower())
    dirs = [any(re.search(pattern, body) for pattern in variants) for variants in (
        (r"\bplatforms\b", r"android\.jar"), (r"\bbuild-tools\b", r"\baapt2?\b", r"\bzipalign\b"),
        (r"\bplatform-tools\b", r"\badb\b"), (r"\bcmdline-tools\b", r"\bsdkmanager\b", r"\bavdmanager\b"))]
    labels = list(re.finditer(r"\b(compile|min|target)\s*sdk(?:version)?\b", body))
    meanings = {"compile": r"kompil|compil|budowan|build", "min": r"najni|najstarsz|minimaln|wspieran|minimum", "target": r"zachowan|deklar|zgodnos|kompatybil|docelow|behavior|opt.in"}
    levels = set()
    for i, label in enumerate(labels):
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        explanation = body[label.end():end]
        if re.search(meanings[label.group(1)], explanation):
            levels.add(label.group(1))
    score = (sum(dirs) + len(levels)) / 7
    # Wszystkie cztery katalogi i trzy poziomy są jawnie wymagane. Wynik 5/7
    # przekracza próg zaliczenia, choć pomija dwa z trzech poziomów API.
    if sum(dirs) < 4 or len(levels) < 3:
        score = min(score, .5)
    return round(score, 2), f"katalogi={sum(dirs)}/4, objaśnione poziomy={len(levels)}/3"

_T: list[Task] = [
    Task(key="androidsdk-struktura", domain="androidsdk", kind="text", level=2,
             tags=["statyczna"],
             title="Android SDK: struktura katalogów i poziomy API",
             prompt=("Opisz cztery główne katalogi instalacji Android SDK: ten z plikami "
                     "platformy, ten z narzędziami budowania, ten z narzędziami do urządzeń oraz "
                     "ten z narzędziami wiersza poleceń. Podaj ich nazwy. Wyjaśnij też trzy "
                     "poziomy API: kompilacji, minimalny i docelowy."),
             max_tokens=1000,
             evaluator=_android_sdk_structure,
             expect="platforms: android.jar dla każdego API. build-tools: aapt2, d8/r8, zipalign — "
                    "narzędzia budowania. platform-tools: adb, fastboot. cmdline-tools: sdkmanager, "
                    "avdmanager (cmdline-tools/<wersja>/bin). Emulator ma osobny katalog emulator/. "
                    "compileSdk = API, przeciw któremu kompilujesz; minSdk = "
                    "najstarsze wspierane urządzenie; targetSdk = API, na którym zadeklarowano "
                    "zgodność zachowania (wpływa na opt-in zmian platformy).",
             solution="platforms: android.jar per API. build-tools: aapt2, d8/r8, zipalign. "
                      "platform-tools: adb/fastboot. cmdline-tools: sdkmanager, avdmanager. "
                      "compileSdk — z czym kompilujesz, minSdk — najniższe wspierane API, "
                      "targetSdk — deklarowane zachowanie platformy.")
]


def fill() -> None:
    register(_T)
