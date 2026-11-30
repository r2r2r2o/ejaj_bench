# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-inotify
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""mvvm-inotify — MVVM: INotifyPropertyChanged i komendy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-inotify", domain="mvvm", kind="text", level=2,
             tags=["statyczna"],
             title="MVVM: INotifyPropertyChanged i komendy",
             prompt=("Jak powiadomić View o zmianie właściwości w ViewModelu? Podaj wzorzec "
                     "implementacji i wyjaśnij, jak podpiąć przycisk bez code-behind."),
             max_tokens=900,
             evaluator=must_have([
                 [["inotifypropertychanged"]],
                 [["propertychanged", "propertychangedeventargs", "raiser"]],
                 [["icommand", "command", "relaycommand", "delegatecommand"]],
                 [["binding", "bind"]],
             ]),
             expect="ViewModel implementuje INotifyPropertyChanged i w setterze podnosi "
                    "PropertyChanged (najlepiej przez CallerMemberName). Przycisk wiąże się przez "
                    "`Command=\"{Binding ZapiszCommand}\"` z implementacją ICommand (RelayCommand).",
             solution="Implementujesz INotifyPropertyChanged, a setter podnosi PropertyChanged "
                      "(CallerMemberName podaje nazwę). Przycisk: Command=\"{Binding ZapiszCommand}\" "
                      "z ICommand, np. RelayCommand/DelegateCommand — bez code-behind.")
]


def fill() -> None:
    register(_T)
