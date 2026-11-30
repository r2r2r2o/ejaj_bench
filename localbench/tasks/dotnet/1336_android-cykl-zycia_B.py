# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=android-cykl-zycia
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""android-cykl-zycia — Android: cykl życia Activity (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _activity_lifecycle_eval(text: str, _reference: str = "") -> tuple[float, str]:
    import re
    body = (text or "").lower()
    starts = [re.search(r"\b" + name + r"\b", body) for name in ("oncreate", "onstart", "onresume")]
    order = all(starts) and starts[0].start() < starts[1].start() < starts[2].start()
    restored = any(x in body for x in ("onrestoreinstancestate", "savedinstance", "bundle"))
    if not order:
        return 0.0, "wymagana kolejność onCreate → onStart → onResume"
    return (1.0, "ok") if restored else (0.5, "brak odtworzenia stanu")

_T: list[Task] = [
    Task(key="android-cykl-zycia", domain="android", kind="text", level=1,
             tags=["statyczna"],
             title="Android: cykl życia Activity (banalne)",
             prompt=("Wymień w kolejności wywołania cyklu życia Activity przy starcie aplikacji "
                     "i wyjaśnij, gdzie odtworzyć stan po obrocie ekranu."),
             max_tokens=900,
             evaluator=_activity_lifecycle_eval,
             expect="onCreate → onStart → onResume (przy starcie), potem onPause → onStop → onDestroy. "
                    "Przy obrocie Activity jest odtwarzana: stan zapisujesz w onSaveInstanceState, a "
                    "odczytujesz w onCreate/onRestoreInstanceState z Bundle.",
             solution="Start: onCreate → onStart → onResume. Zejście: onPause → onStop → onDestroy. "
                      "Obrót ekranu niszczy i tworzy Activity — stan w onSaveInstanceState(Bundle) "
                      "i odczyt w onCreate/onRestoreInstanceState.")
]


def fill() -> None:
    register(_T)
