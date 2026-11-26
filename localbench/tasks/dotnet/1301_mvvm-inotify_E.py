"""mvvm-inotify — MVVM: INotifyPropertyChanged i komendy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-inotify", domain="mvvm", kind="text", difficulty=2,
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
