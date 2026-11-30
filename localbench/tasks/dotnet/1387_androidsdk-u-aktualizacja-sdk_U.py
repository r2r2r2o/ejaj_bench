# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-u-aktualizacja-sdk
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
"""androidsdk-u-aktualizacja-sdk — Android SDK: awaria po aktualizacji narzędzi

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-u-aktualizacja-sdk", domain="androidsdk", level=6,
             tags=["statyczna"],
             title="Android SDK: awaria po aktualizacji narzędzi",
             prompt=(
                 "Po aktualizacji narzędzi budowania projekt przestał się budować, choć kod nie "
                 "zmienił się. Opisz procedurę diagnozy i zabezpieczenie na przyszłość."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["wersj", "version", "pin", "przypie", "kompatybiln"],
                 ["agp", "gradle plugin", "wtyczk", "wtyczka gradle"],
                 ["wrapp", "wrapper", "gradle wrapper", "dystrybucj"],
                 ["matrix", "macierz", "zakres wersji", "kompatybilnoś"],
                 ["wycof", "rollback", "przywró", "przywroc", "poprzedni"],
             ]),
             solution=(
                 "Winowajcą zwykle jest niezgodność WERSJI: wtyczka GRADLE (AGP) wymaga konkretnego "
                 "zakresu wersji GRADLE. Diagnoza: odczytać wymaganą macierz KOMPATYBILNOŚCI "
                 "(AGP ↔ Gradle ↔ JDK ↔ narzędzia budowania) i porównać z projektem. Naprawa: "
                 "PRZYPIĄĆ wersje (WRAPPER z konkretną DYSTRYBUCJĄ, nie „latest”), a w razie "
                 "potrzeby WYCOFAĆ się do poprzedniego zestawu. Zabezpieczenie: WRAPPER w "
                 "repozytorium, zablokowane wersje zależności i MAKIERZ w CI, który sprawdza "
                 "kompatybilność PRZED mergem."
             ),
             expect="Niezgodność AGP↔Gradle↔JDK; wrapper z przypiętą wersją, rollback, macierz.")
]


def fill() -> None:
    register(_T)
