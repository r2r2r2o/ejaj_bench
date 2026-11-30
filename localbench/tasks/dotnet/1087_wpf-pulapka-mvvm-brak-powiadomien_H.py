# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-pulapka-mvvm-brak-powiadomien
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
"""wpf-pulapka-mvvm-brak-powiadomien — Pułapka WPF: binding nie odświeża się

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="wpf-pulapka-mvvm-brak-powiadomien", domain="wpf", level=4,
             tags=STATIC + ["edge"],
             title="Pułapka WPF: binding nie odświeża się",
             prompt=("WPF nie odświeża widoku po zmianie właściwości. Jaka jest najczęstsza "
                     "przyczyna i jak ją naprawić?"),
             max_tokens=700,
             evaluator=must_have([["inotifypropertychanged", "propertychanged"],
                                  ["powiadom", "notify", "raise", "onpropertychanged", "set"]],
                                 ),
             expect="ViewModel nie implementuje `INotifyPropertyChanged` albo nie podnosi "
                    "`PropertyChanged`. Naprawa: dziedziczenie z `INotifyPropertyChanged` i "
                    "`OnPropertyChanged(nameof(X))` w setterze.")
]


def fill() -> None:
    register(_T)
